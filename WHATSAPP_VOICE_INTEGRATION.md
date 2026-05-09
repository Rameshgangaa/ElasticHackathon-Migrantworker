# WhatsApp and Voice Integration Design

## Overview

The Worker Rights Agent should support WhatsApp messaging and voice interactions to reach more migrant workers who may not have access to web browsers or prefer conversational interfaces.

## WhatsApp Integration

### Architecture

```
WhatsApp Business API → Webhook → FastAPI Backend → Response → WhatsApp API
```

### Implementation Steps

1. **Set up WhatsApp Business API**
   - Register for WhatsApp Business API
   - Configure webhook endpoint: `POST /api/v1/whatsapp/webhook`
   - Verify webhook with hub.verify_token

2. **Webhook Handler**
   ```python
   @router.post("/whatsapp/webhook")
   async def whatsapp_webhook(request: dict):
       # Process incoming message
       message = request["entry"][0]["changes"][0]["value"]["messages"][0]
       sender = message["from"]
       text = message["text"]["body"]

       # Process through agent service
       response = await agent_service.process_worker_question(
           QueryRequest(text=text, language="hi"), sender
       )

       # Send response back via WhatsApp API
       await send_whatsapp_message(sender, response.answer)
   ```

3. **Message Processing**
   - Extract text from WhatsApp message
   - Detect language automatically (use langdetect library)
   - Process through existing agent pipeline
   - Format response for WhatsApp (keep under 4096 characters)

### Features

- **Language Detection**: Automatically detect worker's language
- **Session Management**: Maintain conversation context
- **Media Support**: Handle voice messages (convert to text)
- **Quick Replies**: Provide action buttons for common queries

## Voice Integration

### Architecture

```
Voice Input → Speech-to-Text → Agent Processing → Text-to-Speech → Voice Output
```

### Implementation

1. **Speech-to-Text**
   - Use AWS Transcribe or Google Speech-to-Text
   - Support multiple Indian languages
   - Handle background noise and accents

2. **Text-to-Speech**
   - Use AWS Polly with Indian language voices
   - Generate audio responses in worker's language
   - Cache common responses for faster delivery

3. **Voice Webhook**
   ```python
   @router.post("/voice/call")
   async def handle_voice_call(audio_file: UploadFile):
       # Convert speech to text
       text = await speech_to_text(audio_file)

       # Process through agent
       response = await agent_service.process_worker_question(
           QueryRequest(text=text, language=detected_lang), "voice_user"
       )

       # Convert response to speech
       audio_response = await text_to_speech(response.answer, detected_lang)

       return FileResponse(audio_response, media_type="audio/mpeg")
   ```

## Security Considerations

- **Rate Limiting**: Prevent abuse of WhatsApp/voice endpoints
- **Authentication**: Verify WhatsApp webhook signatures
- **Data Privacy**: Don't store voice recordings without consent
- **Content Moderation**: Filter inappropriate content

## Deployment

- **WhatsApp**: Use Meta's WhatsApp Business API
- **Voice**: Integrate with Twilio or AWS Connect
- **Hosting**: Deploy webhook endpoints on EC2 behind API Gateway

## User Experience

- **Conversational Flow**: Natural language processing for follow-up questions
- **Fallback Options**: If voice fails, offer text alternatives
- **Emergency Escalation**: Voice-activated emergency contact for immediate help
- **Multilingual Support**: Seamless language switching during conversation
