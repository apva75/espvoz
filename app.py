import asyncio
import hmac
import os
from fastapi import FastAPI, Header, HTTPException, Query
from fastapi.responses import Response, JSONResponse
import edge_tts

APP_NAME = "APVA75 Edge TTS"
VOICE = "pt-BR-FranciscaNeural"
API_KEY = os.getenv("APVA_API_KEY", "").strip()

app = FastAPI(title=APP_NAME, version="1.0.0")


@app.get("/")
async def root():
    return {"service": APP_NAME, "status": "online", "voice": VOICE}


@app.get("/health")
async def health():
    return {"status": "ok", "voice": VOICE}


@app.get("/tts")
async def tts(
    text: str = Query(..., min_length=1, max_length=240),
    x_apva_key: str | None = Header(default=None, alias="X-APVA-Key"),
):
    if not API_KEY:
        raise HTTPException(status_code=503, detail="APVA_API_KEY nao configurada no servidor")
    if not x_apva_key or not hmac.compare_digest(x_apva_key, API_KEY):
        raise HTTPException(status_code=401, detail="Chave invalida")

    try:
        communicate = edge_tts.Communicate(
            text=text,
            voice=VOICE,
            rate="-2%",
            volume="+0%",
            pitch="+0Hz",
        )
        audio = bytearray()
        async for chunk in communicate.stream():
            if chunk.get("type") == "audio":
                audio.extend(chunk.get("data", b""))

        if not audio:
            raise HTTPException(status_code=502, detail="Edge TTS nao retornou audio")

        return Response(
            content=bytes(audio),
            media_type="audio/mpeg",
            headers={
                "Cache-Control": "no-store",
                "Content-Disposition": 'inline; filename="apva75-voz.mp3"',
                "X-APVA-Voice": VOICE,
            },
        )
    except HTTPException:
        raise
    except Exception as exc:
        # Nao retornar detalhes internos nem credenciais ao cliente.
        raise HTTPException(status_code=502, detail=f"Falha na sintese de voz: {type(exc).__name__}")


@app.exception_handler(404)
async def not_found(_request, _exc):
    return JSONResponse(status_code=404, content={"detail": "Rota nao encontrada"})
