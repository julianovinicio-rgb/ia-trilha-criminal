#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["av>=13,<19", "pillow>=10"]
# ///
"""Imagens com minutagem a partir de vídeo, da Trilha Criminal.

Tira quadros de um vídeo no próprio computador, com o minuto de cada um, e monta
folhas com vários quadros para leitura rápida. O vídeo não é alterado nem enviado
a nenhum serviço: a internet só é usada na primeira vez, para baixar o programa.

O script não descreve a cena, não identifica pessoas e não melhora a imagem. Só
reduz o tamanho, aplica a rotação e a proporção gravadas no arquivo e salva em JPEG.

Uso:
  python ver_video.py diagnostico
  python ver_video.py preparar
  python ver_video.py info VIDEO
  python ver_video.py quadros VIDEO --saida PASTA
         [--inicio HH:MM:SS] [--fim HH:MM:SS] [--intervalo SEGUNDOS]
         [--momentos "00:10:20,00:10:25"] [--todos] [--maximo 36] [--largura 1600]
         [--ampliar "X0,Y0,X1,Y1"]   (região em porcentagem da imagem)
  python ver_video.py autoteste

Com o uv instalado, troque "python" por "uv run --script": ele cria sozinho o
ambiente, sem o passo "preparar". O autoteste usa só a biblioteca padrão.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

VERSAO = "0.1.0"
PASTA_AMBIENTE = Path.home() / ".trilha-criminal" / "video" / "venv"
DEPENDENCIAS = ["av>=13,<19", "pillow>=10"]  # as mesmas do bloco "script" acima
MAXIMO_PADRAO = 36
MAXIMO_ABSOLUTO = 180
INTERVALO_MINIMO = 0.5  # usado só quando o intervalo não é informado
COLUNAS, LINHAS = 3, 3
LARGURA_CELULA = 520
FAIXA = 34  # altura da faixa com o minuto, fora da imagem
SALTO_COM_BUSCA = 5.0  # segundos a partir dos quais compensa pular no arquivo

AVISO = (
    "As imagens são cópias reduzidas de quadros do vídeo, para leitura e localização. "
    "Entre um quadro e outro há instantes que não foram vistos. A minutagem é a do "
    "arquivo, contada do início, e pode diferir do relógio que aparece na gravação. "
    "O vídeo original é a fonte: confira nele, em velocidade normal, antes de afirmar ou citar."
)


class ErroEntrada(Exception):
    pass


# --------------------------------------------------------------------------
# Tempo, nomes e escolha dos quadros (só biblioteca padrão)
# --------------------------------------------------------------------------

def fmt_tempo(segundos):
    """71.5 -> '00:01:11.50'. Centésimos, para dois quadros vizinhos não terem o mesmo minuto."""
    centesimos = int(max(0.0, float(segundos)) * 100 + 1e-6)
    h, resto = divmod(centesimos, 360000)
    m, resto = divmod(resto, 6000)
    s, c = divmod(resto, 100)
    return f"{h:02d}:{m:02d}:{s:02d}.{c:02d}"


def para_nome(segundos):
    return fmt_tempo(segundos).replace(":", "").replace(".", "-")


def ler_tempo(texto):
    """'90', '01:30' ou '00:01:30' -> 90.0 segundos."""
    partes = str(texto).strip().replace(",", ".").split(":")
    try:
        valores = [float(p) for p in partes]
    except ValueError:
        valores = []
    if not 1 <= len(valores) <= 3 or any(not 0 <= v < float("inf") for v in valores):
        raise ErroEntrada(f"tempo inválido: {texto!r}. Use HH:MM:SS, MM:SS ou segundos.")
    segundos = 0.0
    for v in valores:
        segundos = segundos * 60 + v
    return segundos


def escolher_tempos(inicio, fim, intervalo=None, maximo=MAXIMO_PADRAO):
    """Devolve (tempos, intervalo usado, esticado).

    Se o intervalo pedido passar do máximo de quadros, ele é aumentado para cobrir
    o trecho inteiro: cortar o fim em silêncio esconderia parte do vídeo.
    """
    duracao = fim - inicio
    if duracao <= 0:
        raise ErroEntrada(f"trecho vazio: de {fmt_tempo(inicio)} a {fmt_tempo(fim)}.")
    minimo_para_caber = duracao / maximo
    if intervalo is None:
        usado, esticado = max(INTERVALO_MINIMO, minimo_para_caber), False
    else:
        esticado = intervalo < minimo_para_caber - 1e-9
        usado = minimo_para_caber if esticado else intervalo
    tempos, i = [], 0
    while i < maximo and inicio + i * usado < fim - 1e-9:
        tempos.append(round(inicio + i * usado, 3))
        i += 1
    return tempos, usado, esticado


def ler_regiao(texto):
    """'40,30,70,80' -> (0.4, 0.3, 0.7, 0.8): esquerda, topo, direita, base, em porcentagem."""
    try:
        v = tuple(float(p) / 100 for p in str(texto).split(","))
    except ValueError:
        v = ()
    if len(v) != 4 or not (0 <= v[0] < v[2] <= 1 and 0 <= v[1] < v[3] <= 1):
        raise ErroEntrada('região inválida. Use "esquerda,topo,direita,base" em porcentagem, como "40,30,70,80".')
    return v


def pasta_de_saida(video, saida, rotulo):
    """Pasta nova a cada execução: nunca sobrescreve quadros anteriores."""
    nome = f"{Path(video).stem}.quadros-{rotulo}"
    n = 1
    while True:
        pasta = Path(saida) / (nome if n == 1 else f"{nome}-{n}")
        if not pasta.exists():
            return pasta
        n += 1


def sha256_do_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


def texto_indice(meta, quadros, folhas):
    linhas = [
        "QUADROS TIRADOS DE VÍDEO, PARA CONFERÊNCIA NO ORIGINAL", "",
        f"Arquivo: {meta['arquivo']}",
        f"SHA-256 do arquivo: {meta['sha256']}",
        f"Duração do vídeo: {fmt_tempo(meta['duracao'])}",
        f"Imagem original: {meta['largura']} x {meta['altura']}, {meta['fps']} quadros por segundo",
        f"Escolha dos quadros: {meta['escolha']}",
        f"Gerado em: {meta['gerado_em']} (ver_video.py {VERSAO})", "",
        f"Aviso: {AVISO}", "", "Folhas:",
    ]
    linhas += [f"  {f}" for f in folhas]
    linhas += ["", "Quadros (minuto no vídeo, arquivo):"]
    linhas += [f"  {fmt_tempo(t)}  {nome}" for t, nome in quadros]
    return "\n".join(linhas) + "\n"


# --------------------------------------------------------------------------
# Ambiente
# --------------------------------------------------------------------------

def python_do_ambiente():
    return PASTA_AMBIENTE / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def tem_biblioteca():
    try:
        import av  # noqa: F401
        import PIL.Image  # noqa: F401
        return True
    except Exception:  # noqa: BLE001  (a importação pode falhar por DLL, não só por ausência)
        return False


def reexecutar_no_ambiente():
    """Se a biblioteca falta aqui mas o ambiente preparado existe, roda nele."""
    py = python_do_ambiente()
    if tem_biblioteca() or not py.exists() or Path(sys.prefix).resolve() == PASTA_AMBIENTE.resolve():
        return None
    return subprocess.call([str(py), "-B", os.path.abspath(__file__), *sys.argv[1:]])


def instrucoes_de_instalacao():
    aqui = os.path.abspath(__file__)
    return "\n".join([
        "O programa que lê vídeo ainda não está instalado neste computador (cerca de 40 MB).",
        f'  1. Com o uv instalado:   uv run --script "{aqui}" quadros ...',
        f'  2. Só com o Python:      python "{aqui}" preparar   (cria {PASTA_AMBIENTE})',
        "Depois do passo 2, os outros comandos usam o ambiente criado sozinhos.",
    ])


def cmd_diagnostico(_args):
    biblioteca = tem_biblioteca()
    print(f"ver_video.py {VERSAO}")
    print(f"Sistema: {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python em uso: {platform.python_version()} ({sys.executable})")
    print(f"uv: {'instalado' if shutil.which('uv') else 'não encontrado'}")
    print(f"Ambiente preparado ({PASTA_AMBIENTE}): {'existe' if python_do_ambiente().exists() else 'não existe'}")
    print(f"Programa de leitura de vídeo: {'instalado' if biblioteca else 'ausente'}")
    print(f"Espaço livre na pasta do usuário: {shutil.disk_usage(Path.home()).free / 1024 ** 3:.1f} GB")
    if not biblioteca:
        print("\n" + instrucoes_de_instalacao())
    return 0


def cmd_preparar(_args):
    if not (3, 10) <= sys.version_info[:2] <= (3, 13):
        print("Aviso: este Python está fora das versões previstas (3.10 a 3.13). "
              "Se a instalação falhar, use o uv, que baixa a versão certa do Python.")
    if not python_do_ambiente().exists():
        print(f"Criando o ambiente em {PASTA_AMBIENTE} ...", flush=True)
        PASTA_AMBIENTE.parent.mkdir(parents=True, exist_ok=True)
        r = subprocess.call([sys.executable, "-m", "venv", str(PASTA_AMBIENTE)])
        if r != 0 or not python_do_ambiente().exists():
            print("Não foi possível criar o ambiente. Em alguns sistemas falta o pacote python3-venv.")
            return 3
    print("Instalando o programa de leitura de vídeo (cerca de 40 MB) ...", flush=True)
    r = subprocess.call([str(python_do_ambiente()), "-m", "pip", "install", "--upgrade",
                         "--disable-pip-version-check", *DEPENDENCIAS])
    if r != 0:
        print("A instalação falhou. Leia a mensagem acima; sem internet ou com rede restrita ela não conclui.")
        return 3
    print("Ambiente pronto.")
    return 0


# --------------------------------------------------------------------------
# Leitura do vídeo
# --------------------------------------------------------------------------

class Video:
    def __init__(self, caminho):
        import av
        self.caminho = Path(caminho)
        try:
            self.arq = av.open(str(caminho))
        except Exception as e:  # noqa: BLE001
            raise ErroEntrada(f"não foi possível abrir {self.caminho.name}: {e}") from None
        if not self.arq.streams.video:
            self.arq.close()
            raise ErroEntrada(f"{self.caminho.name} não tem imagem, só áudio.")
        self.faixa = self.arq.streams.video[0]
        self.faixa.thread_type = "AUTO"
        # A minutagem conta do início do arquivo, como nos programas de vídeo e na transcrição.
        self.zero = (self.arq.start_time or 0) / av.time_base
        self.duracao = self._duracao(av.time_base)
        self.largura, self.altura = self.faixa.codec_context.width, self.faixa.codec_context.height
        taxa = self.faixa.average_rate
        self.fps = f"{float(taxa):.2f}".rstrip("0").rstrip(".") if taxa else "?"

    def _duracao(self, base):
        if self.arq.duration:
            return self.arq.duration / base
        if self.faixa.duration:
            return float(self.faixa.duration * self.faixa.time_base)
        # Gravação de câmera às vezes não informa a duração: percorre os pacotes.
        fim = 0.0
        for p in self.arq.demux(self.faixa):
            if p.pts is not None:
                fim = max(fim, float((p.pts + (p.duration or 0)) * p.time_base) - self.zero)
        self._buscar(0)
        if fim <= 0:
            raise ErroEntrada(f"não foi possível medir a duração de {self.caminho.name}.")
        return fim

    def _buscar(self, t):
        import av
        try:
            self.arq.seek(int((max(0.0, t) + self.zero) / self.faixa.time_base), stream=self.faixa, backward=True)
        except av.error.FFmpegError as e:
            raise ErroEntrada(
                f"{self.caminho.name} está num formato que não permite ir a um minuto determinado ({e}). "
                "É comum em gravação de câmera: exporte em MP4 pelo programa da própria câmera.") from None

    def _tempo(self, quadro):
        return None if quadro.time is None else float(quadro.time) - self.zero

    def _decodificar(self):
        import av
        falhas = 0
        for pacote in self.arq.demux(self.faixa):
            try:
                yield from pacote.decode()
            except av.error.InvalidDataError:
                falhas += 1  # trecho danificado: segue, mas sem esconder
                if falhas == 1:
                    print("Aviso: o arquivo tem trecho danificado; pode faltar imagem.", flush=True)

    def quadros(self, tempos):
        """Para cada tempo pedido, devolve o quadro que está na tela naquele instante."""
        i, n = 0, len(tempos)
        while i < n:
            self._buscar(tempos[i])
            anterior = None
            recomecar = False
            for q in self._decodificar():
                t = self._tempo(q)
                if t is None:
                    continue
                while i < n and tempos[i] < t - 1e-6:
                    mostrado = anterior or (t, q)
                    yield tempos[i], mostrado[0], mostrado[1]
                    i += 1
                    if i < n and tempos[i] - t > SALTO_COM_BUSCA:
                        recomecar = True
                        break
                if recomecar or i >= n:
                    break
                anterior = (t, q)
            if recomecar or i >= n:
                continue
            # Fim do arquivo: o último quadro responde pelos tempos que sobraram.
            if anterior is None:
                return
            while i < n:
                yield tempos[i], anterior[0], anterior[1]
                i += 1

    def todos(self, inicio, fim):
        """Todos os quadros gravados entre inicio e fim, sem pular nenhum."""
        self._buscar(inicio)
        for q in self._decodificar():
            t = self._tempo(q)
            if t is None or t < inicio - 1e-6:
                continue
            if t >= fim - 1e-6:
                return
            yield t, t, q

    def imagem(self, quadro, largura_maxima, regiao=None):
        img = quadro.to_image()
        sar = self.faixa.sample_aspect_ratio
        if sar and sar > 0 and abs(float(sar) - 1) > 0.01:  # câmera que grava pixel não quadrado
            img = img.resize((max(1, round(img.width * float(sar))), img.height))
        giro = getattr(quadro, "rotation", 0) or 0
        if giro:
            img = img.rotate(giro, expand=True)
        if regiao:
            x0, y0, x1, y1 = regiao
            img = img.crop((int(x0 * img.width), int(y0 * img.height),
                            max(int(x0 * img.width) + 1, int(x1 * img.width)),
                            max(int(y0 * img.height) + 1, int(y1 * img.height))))
            if img.width < 1000:  # só aumenta o tamanho: não cria detalhe que não existe
                img = img.resize((1000, max(1, round(img.height * 1000 / img.width))))
        if img.width > largura_maxima:
            img = img.resize((largura_maxima, max(1, round(img.height * largura_maxima / img.width))))
        return img.convert("RGB")

    def fechar(self):
        self.arq.close()


def montar_folha(itens, destino):
    """Folha com até 9 quadros. O minuto vai numa faixa acima, sem cobrir a imagem."""
    from PIL import Image, ImageDraw, ImageFont
    alto = max(img.height * LARGURA_CELULA // img.width for _, img in itens)
    alto = min(alto, LARGURA_CELULA * 4 // 3)
    colunas = min(COLUNAS, len(itens))
    linhas = (len(itens) + COLUNAS - 1) // COLUNAS
    folha = Image.new("RGB", (colunas * (LARGURA_CELULA + 8) + 8, linhas * (alto + FAIXA + 8) + 8), "white")
    caneta = ImageDraw.Draw(folha)
    try:
        fonte = ImageFont.load_default(size=24)
    except TypeError:
        fonte = ImageFont.load_default()
    for k, (t, img) in enumerate(itens):
        x = 8 + (k % COLUNAS) * (LARGURA_CELULA + 8)
        y = 8 + (k // COLUNAS) * (alto + FAIXA + 8)
        mini = img.copy()
        mini.thumbnail((LARGURA_CELULA, alto))
        caneta.rectangle([x, y, x + LARGURA_CELULA - 1, y + FAIXA - 1], fill="black")
        caneta.text((x + 8, y + 3), fmt_tempo(t), fill="white", font=fonte)
        folha.paste(mini, (x + (LARGURA_CELULA - mini.width) // 2, y + FAIXA))
    folha.save(destino, quality=88)


def abrir(caminho):
    if not Path(caminho).is_file():
        raise ErroEntrada(f"arquivo não encontrado: {caminho}")
    return Video(caminho)


def cmd_info(args):
    v = abrir(args.video)
    print(f"Arquivo: {v.caminho.name}")
    print(f"Duração: {fmt_tempo(v.duracao)}")
    print(f"Imagem: {v.largura} x {v.altura}, {v.fps} quadros por segundo")
    print(f"Tem áudio: {'sim' if v.arq.streams.audio else 'não'}")
    v.fechar()
    return 0


def cmd_quadros(args):
    if not 1 <= args.maximo <= MAXIMO_ABSOLUTO:
        raise ErroEntrada(f"--maximo vai de 1 a {MAXIMO_ABSOLUTO}.")
    if args.intervalo is not None and not 0 < args.intervalo < float("inf"):
        raise ErroEntrada("--intervalo precisa ser maior que zero.")
    if args.largura < 320:
        raise ErroEntrada("--largura mínima: 320.")
    if args.momentos and (args.inicio is not None or args.fim is not None or args.intervalo is not None):
        raise ErroEntrada("--momentos não se combina com --inicio, --fim ou --intervalo.")
    if args.todos and (args.momentos or args.intervalo is not None):
        raise ErroEntrada("--todos não se combina com --momentos nem --intervalo.")
    regiao = ler_regiao(args.ampliar) if args.ampliar else None
    v = abrir(args.video)
    try:
        if args.momentos:
            tempos = sorted({ler_tempo(m) for m in args.momentos.split(",") if m.strip()})
            if not tempos:
                raise ErroEntrada("--momentos está vazio.")
            if len(tempos) > MAXIMO_ABSOLUTO:
                raise ErroEntrada(f"no máximo {MAXIMO_ABSOLUTO} momentos por vez.")
            if tempos[-1] >= v.duracao:
                raise ErroEntrada(f"{fmt_tempo(tempos[-1])} passa do fim do vídeo ({fmt_tempo(v.duracao)}).")
            rotulo = f"momentos-{para_nome(tempos[0])}-a-{para_nome(tempos[-1])}"
            escolha = "momentos indicados"
            origem = v.quadros(tempos)
        else:
            inicio = args.inicio or 0.0
            if inicio >= v.duracao:
                raise ErroEntrada(f"o início ({fmt_tempo(inicio)}) passa do fim do vídeo ({fmt_tempo(v.duracao)}).")
            fim = min(args.fim, v.duracao) if args.fim is not None else v.duracao
            rotulo = f"{para_nome(inicio)}-a-{para_nome(fim)}"
            if args.todos:
                if inicio >= fim:
                    raise ErroEntrada(f"trecho vazio: de {fmt_tempo(inicio)} a {fmt_tempo(fim)}.")
                taxa = float(v.faixa.average_rate or 30)
                if (fim - inicio) * taxa > MAXIMO_ABSOLUTO:
                    raise ErroEntrada(f"com --todos este trecho passaria de {MAXIMO_ABSOLUTO} quadros. "
                                      f"Use no máximo {MAXIMO_ABSOLUTO / taxa:.0f} segundos por vez.")
                usado, esticado, origem = 0, False, v.todos(inicio, fim)
            else:
                tempos, usado, esticado = escolher_tempos(inicio, fim, args.intervalo, args.maximo)
                origem = v.quadros(tempos)
            escolha = f"de {fmt_tempo(inicio)} a {fmt_tempo(fim)}, " + (
                "todos os quadros da gravação" if args.todos else f"cerca de um quadro a cada {usado:.2f} s")
            if esticado:
                print(f"Aviso: com {args.intervalo:g} s passaria de {args.maximo} quadros. Usado um a cada "
                      f"{usado:.2f} s, para cobrir o trecho inteiro. Para ver mais de perto, divida o trecho.")

        if regiao:
            rotulo += "-ampliado"
            escolha += f"; região ampliada {args.ampliar} (porcentagem), sem acréscimo de detalhe"
        print("Calculando o SHA-256 e tirando os quadros ...", flush=True)
        sha = sha256_do_arquivo(args.video)
        pasta = pasta_de_saida(args.video, args.saida, rotulo)
        pasta.mkdir(parents=True)
        feitos, vistos, grupo, folhas = [], set(), [], []

        def fechar_folha():
            if grupo:
                nome = f"folha-{len(folhas) + 1:02d}.jpg"
                montar_folha(grupo, pasta / nome)
                folhas.append(nome)
                grupo.clear()

        for _pedido, real, quadro in origem:
            real = max(0.0, real)
            if round(real, 3) in vistos:  # vídeo com poucos quadros: não repete o mesmo
                continue
            vistos.add(round(real, 3))
            img = v.imagem(quadro, args.largura, regiao)
            nome = f"quadro-{len(feitos) + 1:03d}-{para_nome(real)}.jpg"
            img.save(pasta / nome, quality=90)
            feitos.append((real, nome))
            grupo.append((real, img))
            if len(grupo) == COLUNAS * LINHAS:
                fechar_folha()
        fechar_folha()
        if not feitos:
            pasta.rmdir()
            raise ErroEntrada("nenhum quadro pôde ser lido neste trecho.")
        meta = {"arquivo": Path(args.video).name, "sha256": sha, "duracao": v.duracao, "largura": v.largura,
                "altura": v.altura, "fps": v.fps, "escolha": escolha,
                "gerado_em": datetime.now().strftime("%d/%m/%Y %H:%M")}
        (pasta / "indice.txt").write_text(texto_indice(meta, feitos, folhas), encoding="utf-8")
    finally:
        v.fechar()
    print(f"Escolha: {escolha}")
    print(f"Quadros: {len(feitos)}. Folhas: {len(folhas)}.")
    for f in folhas:
        print(f"Folha: {pasta / f}")
    print(f"Índice: {pasta / 'indice.txt'}")
    return 0


# --------------------------------------------------------------------------
# Autoteste (só biblioteca padrão)
# --------------------------------------------------------------------------

def cmd_autoteste(_args):
    feitas, falhas = 0, []

    def confere(nome, condicao):
        nonlocal feitas
        feitas += 1
        if not condicao:
            falhas.append(nome)

    confere("tempo com centésimos", fmt_tempo(71.5) == "00:01:11.50")
    confere("centésimo exato não cai", fmt_tempo(0.29) == "00:00:00.29" and fmt_tempo(4.1) == "00:00:04.10")
    confere("não arredonda para frente", fmt_tempo(59.999) == "00:00:59.99")
    confere("tempo negativo vira zero", fmt_tempo(-1) == "00:00:00.00")
    confere("tempo para nome", para_nome(3661.2) == "010101-20")
    confere("lê região", ler_regiao("40,30,70,80") == (0.4, 0.3, 0.7, 0.8))
    for ruim in ("", "1,2,3", "70,0,40,100", "0,0,120,50"):
        try:
            ler_regiao(ruim)
            confere(f"recusa região {ruim!r}", False)
        except ErroEntrada:
            confere(f"recusa região {ruim!r}", True)
    confere("lê tempos", [ler_tempo(x) for x in ("90", "01:30", "00:01:30", "1:02:03")] == [90, 90, 90, 3723])
    for ruim in ("", "a:b", "1:2:3:4", "-5", "1::2", "nan", "inf"):
        try:
            ler_tempo(ruim)
            confere(f"recusa tempo {ruim!r}", False)
        except ErroEntrada:
            confere(f"recusa tempo {ruim!r}", True)

    t, usado, esticado = escolher_tempos(0, 10)
    confere("trecho curto usa meio segundo", usado == 0.5 and len(t) == 20 and t[-1] == 9.5)
    t, usado, esticado = escolher_tempos(0, 3600)
    confere("vídeo longo respeita o máximo", len(t) == 36 and usado == 100 and not esticado)
    t, usado, esticado = escolher_tempos(60, 120, 0.1, 30)
    confere("intervalo estica para cobrir tudo", esticado and len(t) == 30 and t[0] == 60 and t[-1] == 118)
    t, usado, esticado = escolher_tempos(60, 63, 1)
    confere("intervalo pedido é respeitado", t == [60, 61, 62] and not esticado)
    try:
        escolher_tempos(5, 5)
        confere("recusa trecho vazio", False)
    except ErroEntrada:
        confere("recusa trecho vazio", True)

    with tempfile.TemporaryDirectory() as tmp:
        p = pasta_de_saida("camera.mp4", tmp, "x")
        confere("nome da pasta", p.name == "camera.quadros-x")
        p.mkdir()
        confere("não sobrescreve", pasta_de_saida("camera.mp4", tmp, "x").name == "camera.quadros-x-2")
        arq = Path(tmp) / "abc.bin"
        arq.write_bytes(b"abc")
        confere("sha256", sha256_do_arquivo(arq).startswith("ba7816bf8f01cfea"))

    meta = {"arquivo": "camera-ficticia.mp4", "sha256": "0" * 64, "duracao": 20, "largura": 640, "altura": 480,
            "fps": "15", "escolha": "teste", "gerado_em": "01/01/2026 10:00"}
    indice = texto_indice(meta, [(1.5, "quadro-001.jpg")], ["folha-01.jpg"])
    confere("índice traz hash, aviso e minuto",
            "0" * 64 in indice and AVISO in indice and "00:00:01.50  quadro-001.jpg" in indice)
    confere("travessão ausente no aviso", "\u2014" not in AVISO and "\u2013" not in AVISO)

    print(f"autoteste: {feitas} verificações, {len(falhas)} falha(s)" + (": " + "; ".join(falhas) if falhas else ""))
    return 1 if falhas else 0


# --------------------------------------------------------------------------
# Linha de comando
# --------------------------------------------------------------------------

def tempo_arg(texto):
    try:
        return ler_tempo(texto)
    except ErroEntrada as e:
        raise argparse.ArgumentTypeError(str(e)) from None


def montar_parser():
    p = argparse.ArgumentParser(description="Imagens com minutagem a partir de vídeo (Trilha Criminal).")
    sub = p.add_subparsers(dest="comando", required=True)
    sub.add_parser("diagnostico", help="mostra o que está instalado neste computador")
    sub.add_parser("preparar", help="cria o ambiente e instala o programa")
    pi = sub.add_parser("info", help="duração e tamanho do vídeo")
    pi.add_argument("video")
    pq = sub.add_parser("quadros", help="tira quadros de um vídeo")
    pq.add_argument("video")
    pq.add_argument("--saida", required=True, help="pasta onde gravar")
    pq.add_argument("--inicio", type=tempo_arg, default=None)
    pq.add_argument("--fim", type=tempo_arg, default=None)
    pq.add_argument("--intervalo", type=float, default=None, help="segundos entre um quadro e outro")
    pq.add_argument("--momentos", default="", help="tempos exatos, separados por vírgula")
    pq.add_argument("--todos", action="store_true", help="todos os quadros do trecho, sem pular nenhum")
    pq.add_argument("--ampliar", default="", help="região em porcentagem: esquerda,topo,direita,base")
    pq.add_argument("--maximo", type=int, default=MAXIMO_PADRAO)
    pq.add_argument("--largura", type=int, default=1600, help="largura máxima de cada quadro salvo")
    sub.add_parser("autoteste", help="confere as funções do script, sem usar vídeo")
    return p


def main():
    for fluxo in (sys.stdout, sys.stderr):
        try:
            fluxo.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass
    args = montar_parser().parse_args()
    if args.comando in ("diagnostico", "info", "quadros"):
        codigo = reexecutar_no_ambiente()
        if codigo is not None:
            return codigo
        if args.comando != "diagnostico" and not tem_biblioteca():
            print(instrucoes_de_instalacao())
            return 3
    try:
        return {"diagnostico": cmd_diagnostico, "preparar": cmd_preparar, "info": cmd_info,
                "quadros": cmd_quadros, "autoteste": cmd_autoteste}[args.comando](args)
    except ErroEntrada as e:
        print(f"ERRO: {e}")
        return 2
    except KeyboardInterrupt:
        print("\nInterrompido.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
