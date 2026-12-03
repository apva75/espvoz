# APVA75 - Edge TTS (FranciscaNeural)

Pequeno serviço HTTP para gerar MP3 usando `edge-tts` e a voz `pt-BR-FranciscaNeural`.
O ESP32 chama `/tts?text=...` e recebe `audio/mpeg`.

> O `edge-tts` usa o serviço online de leitura do Microsoft Edge por uma interface comunitária/não oficial. Nao e uma API Azure oficial e nao possui SLA. A disponibilidade pode mudar.

## Publicar no Render (plano Free)

1. Crie uma conta gratuita em https://render.com/ .
2. Crie um repositorio GitHub novo chamado `APVA75-EdgeTTS` e envie estes quatro arquivos: `app.py`, `requirements.txt`, `render.yaml` e `README.md`.
3. No Render, escolha **New + > Blueprint** e conecte esse repositorio.
4. Na configuracao, defina `APVA_API_KEY` como uma senha longa aleatoria. Nao use a senha do Wi-Fi nem uma senha pessoal.
5. Publique. O Render mostrara uma URL parecida com `https://apva75-edge-tts.onrender.com`.
6. Teste primeiro `https://SUA-URL/health`. Deve retornar JSON com `status: ok` e `voice: pt-BR-FranciscaNeural`.

## Testar a geracao

No PowerShell, substitua URL e CHAVE pelos valores do seu servico:

```powershell
$headers = @{ "X-APVA-Key" = "SUA_CHAVE_APVA" }
$url = "https://SUA-URL/tts?text=Bom%20dia.%20Sao%20oito%20horas.%20Em%20Bage%2C%20a%20temperatura%20atual%20e%2022%20graus."
Invoke-WebRequest -Uri $url -Headers $headers -OutFile "$env:USERPROFILE\Desktop\teste_apva75.mp3"
```

Abra `teste_apva75.mp3` para ouvir a voz.

## Limites do plano gratuito Render

O servico gratuito pode dormir apos 15 minutos sem requisicoes e demora aproximadamente um minuto para acordar. Ha 750 horas gratuitas de instancia por workspace/mes. O ESP32 deve antecipar a solicitacao da fala (por exemplo, pedir o audio pouco antes da hora cheia) para compensar o despertar. O Render pode reiniciar servicos gratuitos; nao e hospedagem com disponibilidade garantida.

## Seguranca

- Nunca publique a chave `APVA_API_KEY` no GitHub.
- O ESP32 devera enviar a chave no cabecalho `X-APVA-Key` por HTTPS.
- A chave nao deve ser exibida na pagina HTML de controle.
