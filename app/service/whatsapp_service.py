from glob import glob
import os
from functools import wraps
from fastapi.responses import JSONResponse
from typing import Dict, Any
import json

from model.whatsapp_model import WhatsAppWebhook, Message
from tools.whatsapp_tools import WhatsAppTools
from tools.transformer_tools import OCRTools, LLMTools
from config import settings
from logger import log

class WhatsAppService:
    def __init__(self):
        self.wpp_tools = WhatsAppTools()
        log.info("WhatsAppService initialized")

    def _send_url_to_broker(self, url: str) -> JSONResponse:
        """
        Send url to broker
        """
        try:
            log.info("Sending url to broker", url=url)
        except Exception as e:
            log.error(e, "Error sending url to broker")
            return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})

    
    def _handle_message(self, message: Message) -> JSONResponse:
        """
        Main handler for incoming WhatsApp messages. Checks if already processed, extracts text, gets info, saves output, and sends response.
        """
        try:
            if not message or not message.type:
                log.error("Invalid message format received")
                raise ValueError("Invalid message format")
            
            # Check if message was already processed
            if self.wpp_tools.is_message_already_processed(message):
                log.info("Message already processed", message_id=message.id)
                return JSONResponse(
                    status_code=200,
                    content={"status": "skipped", "message": "Message already processed"}
                )

            log.info("Handling message", message_type=message.type, message_id=message.id)

            # Send url to broker
            self._send_url_to_broker(message.url)
            log.debug("Url sent to broker", message_id=message.id, url=message.url)
            

            return JSONResponse(
                status_code=200,
                content={"status": "success", "message": "Message handled successfully", "data": message.url}
            )

        except Exception as e:
            log.error(e, "Error handling message", message_id=getattr(message, 'id', 'unknown'))
            return JSONResponse(
                status_code=500,
                content={"status": "error", "message": str(e)}
            )

    async def handle_webhook(self, webhook: WhatsAppWebhook) -> JSONResponse:
        """
        Main entrypoint for WhatsApp webhook events. Handles message and status update events.
        """
        try:
            if not webhook or not webhook.entry:
                log.error("Invalid webhook format received")
                raise ValueError("Invalid webhook format")

            webhook_type = self.wpp_tools.check_webhook_type(webhook=webhook)
            log.info("Processing webhook", webhook_type=webhook_type)

            if webhook_type == "message":
                message = webhook.entry[0].changes[0].value.messages[0]
                return self._handle_message(message=message)
            else:
                log.info("Webhook processed (not a message)", webhook_type=webhook_type)
                return JSONResponse(
                    status_code=200,
                    content={"status": "ok", "message": f"Processed {webhook_type} webhook"}
                )
        except Exception as e:
            log.error(e, "Error handling webhook")
            return JSONResponse(
                status_code=500,
                content={"status": "error", "message": str(e)}
            )