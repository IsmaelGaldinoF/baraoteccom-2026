import network
import time
import gc
import ujson
import urequests

from machine import Pin, I2C

# ========================================
# IRRIGATECH - ESP8266
# ========================================

# 1. WIFI E SERVIDOR PYTHON

SSID = "SSID_DA_REDE"
SENHA = "SENHA_DA_REDE"

URL_SERVIDOR_PYTHON = "http://servidor-de-teste.example/rota-de-telemetria"

# ========================================
# 2. ADS1115
# ========================================

i2c = I2C(
    scl=Pin(5),
    sda=Pin(4)
)

ADS_ADDR = 0x48

# ========================================
# 3. RELE E BOMBA
# ========================================

RELE_PIN = 14 # D5

rele = Pin(RELE_PIN, Pin.OUT)

RELE_LIGADO = 1
RELE_DESLIGADO = 0

rele.value(RELE_DESLIGADO)

# ========================================
# 4. CONFIGURACAO DO SISTEMA
# ========================================

MODO_TESTE = False

UMIDADE_MINIMA = 35

TEMPO_PULSO_MS = 1000
TEMPO_ABSORCAO_MS = 10000
MAX_PULSOS = 5

INTERVALO_NOVO_CICLO_MS = 60000

ultima_irrigacao = None

# ========================================
# 5. CALIBRACAO DOS SENSORES
# ========================================

SECO_1, UMIDO_1 = 22928, 9952
SECO_2, UMIDO_2 = 22928, 9488
SECO_3, UMIDO_3 = 22928, 9952

# ========================================
# 6. LEITURA DO ADS1115
# ========================================

def ler_ads1115(canal):

    mux = 4 + canal

    config = (
        0x8000 |
        (mux << 12) |
        0x0200 |
        0x0100 |
        0x0080 |
        0x0003
    )

    dados_config = bytes([
        0x01,
        (config >> 8) & 0xFF,
        config & 0xFF
    ])

    i2c.writeto(ADS_ADDR, dados_config)

    time.sleep_ms(10)

    i2c.writeto(ADS_ADDR, b"\x00")

    dados = i2c.readfrom(ADS_ADDR, 2)

    valor = (dados[0] << 8) | dados[1]

    if valor > 32767:
        valor -= 65536

    if valor < 0:
        valor = 0

    return valor

# ========================================
# 7. CONVERSAO DE UMIDADE
# ========================================

def converter_umidade(valor, seco, umido):

    if seco == umido:
        return 0

    porcentagem = (
        (seco - valor) * 100 // (seco - umido)
    )

    porcentagem = max(0, min(100, porcentagem))

    if porcentagem <= 3:
        return 0

    if porcentagem >= 97:
        return 100

    return porcentagem

# ========================================
# 8. CONVERSAO DE LUMINOSIDADE
# ========================================

def converter_luminosidade(valor):

    valor = max(0, min(32767, valor))

    luminosidade = valor * 100 // 32767

    return max(0, min(100, luminosidade))

# ========================================
# 9. LEITURA COMPLETA DOS SENSORES
# ========================================

def ler_umidade_completa():

    bruto1 = ler_ads1115(0)
    bruto2 = ler_ads1115(1)
    bruto3 = ler_ads1115(2)

    umidade1 = converter_umidade(
        bruto1, SECO_1, UMIDO_1
    )

    umidade2 = converter_umidade(
        bruto2, SECO_2, UMIDO_2
    )

    umidade3 = converter_umidade(
        bruto3, SECO_3, UMIDO_3
    )

    media = (
        umidade1 + umidade2 + umidade3
    ) // 3

    return umidade1, umidade2, umidade3, media

# ========================================
# 10. CONTROLE GRADUAL DA BOMBA
# ========================================

def controlar_bomba(umidade):

    global ultima_irrigacao

    if MODO_TESTE:

        rele.value(RELE_DESLIGADO)

        print("MODO DE TESTE ATIVO")
        print("BOMBA: DESLIGADA")

        return "teste"

    if umidade >= UMIDADE_MINIMA:

        rele.value(RELE_DESLIGADO)

        print("UMIDADE SUFICIENTE")
        print("BOMBA: DESLIGADA")

        return "desligada"

    agora = time.ticks_ms()

    if ultima_irrigacao is not None:

        intervalo = time.ticks_diff(
            agora,
            ultima_irrigacao
        )

        if intervalo < INTERVALO_NOVO_CICLO_MS:

            rele.value(RELE_DESLIGADO)

            print("AGUARDANDO PROXIMO CICLO")

            return "aguardando"

    print("\nSOLO ABAIXO DO LIMITE")
    print("INICIANDO IRRIGACAO GRADUAL")

    for ciclo in range(MAX_PULSOS):

        # CONFERE A UMIDADE ANTES DE CADA PULSO

        umidade1, umidade2, umidade3, media = (
            ler_umidade_completa()
        )

        print("\n----------------------------")
        print("CICLO:", ciclo + 1)
        print("Sensor 1:", umidade1, "%")
        print("Sensor 2:", umidade2, "%")
        print("Sensor 3:", umidade3, "%")
        print("MEDIA:", media, "%")

        if media >= UMIDADE_MINIMA:

            rele.value(RELE_DESLIGADO)

            print("UMIDADE SUFICIENTE!")
            print("IRRIGACAO FINALIZADA")

            ultima_irrigacao = time.ticks_ms()

            return "desligada"

        # PULSO DE AGUA

        print("LIBERANDO AGUA POR 1 SEGUNDO")

        rele.value(RELE_LIGADO)

        try:

            time.sleep_ms(TEMPO_PULSO_MS)

        finally:

            rele.value(RELE_DESLIGADO)

        print("BOMBA DESLIGADA")
        print("AGUARDANDO ABSORCAO DA AGUA")

        time.sleep_ms(TEMPO_ABSORCAO_MS)

    # LIMITE DE PULSOS ATINGIDO

    rele.value(RELE_DESLIGADO)

    ultima_irrigacao = time.ticks_ms()

    print("\nLIMITE DE PULSOS ATINGIDO")
    print("AGUARDANDO NOVA AVALIACAO")

    return "limite_pulsos"

# ========================================
# 11. CONEXAO WIFI
# ========================================

def conectar_wifi():

    wifi = network.WLAN(network.STA_IF)

    wifi.active(True)

    print("\nConectando ao Wi-Fi...")

    if not wifi.isconnected():

        wifi.connect(SSID, SENHA)

        tentativas = 0

        while not wifi.isconnected():

            print(".", end="")

            time.sleep(1)

            tentativas += 1

            if tentativas >= 30:

                raise Exception(
                    "Nao foi possivel conectar ao Wi-Fi"
                )

    print("\nWi-Fi conectado!")

    print("IP do ESP8266:", wifi.ifconfig()[0])

    return wifi

# ========================================
# 12. ENVIO PARA SERVIDOR PYTHON
# ========================================

def enviar_para_python(
    sensor1,
    sensor2,
    sensor3,
    media,
    luminosidade,
    bomba
):

    dados = {
        "sensor1": sensor1,
        "sensor2": sensor2,
        "sensor3": sensor3,
        "media": media,
        "luminosidade": luminosidade,
        "bomba": bomba
    }

    payload = ujson.dumps(dados)

    headers = {
        "Content-Type": "application/json"
    }

    resposta = None

    try:

        gc.collect()

        print("\nEnviando dados para o servidor Python...")

        resposta = urequests.post(
            URL_SERVIDOR_PYTHON,
            headers=headers,
            data=payload
        )

        print("Status HTTP:", resposta.status_code)

        print("Resposta do servidor:", resposta.text)

    except Exception as erro:

        print("Erro ao enviar dados:", erro)

    finally:

        if resposta is not None:
            resposta.close()

        gc.collect()

# ========================================
# 13. INICIALIZACAO DO IRRIGATECH
# ========================================

print("\n============================")
print("IRRIGATECH")
print("============================")

print("\nPROCURANDO ADS1115...")

dispositivos = i2c.scan()

if ADS_ADDR not in dispositivos:

    rele.value(RELE_DESLIGADO)

    raise Exception("ADS1115 nao encontrado!")

print("ADS1115 encontrado!")

wifi = conectar_wifi()

# ========================================
# 14. LOOP PRINCIPAL
# ========================================

while True:

    try:

        if not wifi.isconnected():

            print("\nWi-Fi desconectado!")

            rele.value(RELE_DESLIGADO)

            wifi = conectar_wifi()

        # LEITURA DOS SENSORES

        bruto1 = ler_ads1115(0)
        bruto2 = ler_ads1115(1)
        bruto3 = ler_ads1115(2)

        bruto_luz = ler_ads1115(3)

        print("\n============================")
        print("VALORES BRUTOS DO ADS1115")
        print("============================")

        print("Sensor 1:", bruto1)
        print("Sensor 2:", bruto2)
        print("Sensor 3:", bruto3)
        print("Luminosidade:", bruto_luz)

        # CONVERSAO DE UMIDADE

        umidade1 = converter_umidade(
            bruto1, SECO_1, UMIDO_1
        )

        umidade2 = converter_umidade(
            bruto2, SECO_2, UMIDO_2
        )

        umidade3 = converter_umidade(
            bruto3, SECO_3, UMIDO_3
        )

        luminosidade = converter_luminosidade(
            bruto_luz
        )

        media_umidade = (
            umidade1 + umidade2 + umidade3
        ) // 3

        print("\n============================")
        print("LEITURAS DOS SENSORES")
        print("============================")

        print("Sensor 1:", umidade1, "%")
        print("Sensor 2:", umidade2, "%")
        print("Sensor 3:", umidade3, "%")
        print("Media:", media_umidade, "%")
        print("Limite:", UMIDADE_MINIMA, "%")
        print("Luminosidade:", luminosidade, "%")

        # CONTROLE GRADUAL

        status_bomba = controlar_bomba(media_umidade)

        # LEITURA ATUALIZADA PARA ENVIO

        umidade1, umidade2, umidade3, media_umidade = (
            ler_umidade_completa()
        )

        print("\nMEDIA FINAL:", media_umidade, "%")
        print("STATUS DA BOMBA:", status_bomba)

        # ENVIO PARA PYTHON / SUPABASE

        enviar_para_python(
            umidade1,
            umidade2,
            umidade3,
            media_umidade,
            luminosidade,
            status_bomba
        )

    except Exception as erro:

        print("\nERRO GERAL:", erro)

        rele.value(RELE_DESLIGADO)

        time.sleep(2)

    gc.collect()

    time.sleep(10)