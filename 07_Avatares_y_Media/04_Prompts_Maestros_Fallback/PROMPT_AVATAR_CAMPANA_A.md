# PROMPTS MAESTROS Y PROTOCOLO DE FALLBACK EXTERNO (CAMPANA A)
**Especialistas #8 (Avatares Hiperrealistas) y #22 (Detección de Modelos IA & Fallback)**

---

## 1. Generación de Base Visual Fija (Midjourney v6.1 / Flux Pro)
Para mantener la consistencia del rostro de "Valeria Mendoza", se debe utilizar siempre la misma semilla (`seed: 4829104`):

```text
Professional Venezuelan female legal and real estate advisor, 33 years old, light warm tan skin tone, warm brown eyes, elegant dark brown hair neatly tied back, wearing modern navy blue tailored blazer over silk white blouse, subtle small pearl earrings, seated in a bright modern office, blurred architectural background with warm indoor plants, soft natural studio lighting, ultra-realistic portrait, shot on Sony A7 IV 85mm f/1.4, 8k resolution, photorealistic, natural skin texture, professional demeanor --ar 9:16 --seed 4829104 --v 6.1 --style raw
```

---

## 2. Configuración de Voz y Audio (ElevenLabs / Edge-TTS)
- **Voz Base:** Voz latina femenina profesional, cálida y con dicción neutra venezolana.
- **ElevenLabs Voice Settings:**
  - *Model:* Multilingual v2
  - *Stability:* 68%
  - *Clarity + Similarity:* 82%
  - *Style Exaggeration:* 0%
- **Texto con Puntuación y Respiración:**
  ```text
  ¿Quieres comprar casa en Venezuela para tu familia... pero temes perder tu dinero a la distancia? La mayoría cree que es obligatorio viajar o confiar en desconocidos. La realidad es que la ley venezolana permite comprar 100% legal mediante un poder especial consular debidamente registrado. Para blindar tu compra antes de transferir un solo dólar, debes exigir tres cosas: ficha catastral actualizada, certificado de gravámenes y un protocolo de pago con liberación contra firma en registro. Así garantizas que la propiedad esté libre de hipotecas, embargos o herencias inconclusas. Cero riesgos para tu patrimonio familiar. Descarga nuestra guía legal gratuita para compradores en el exterior en el enlace del primer comentario. ¡Hablemos por WhatsApp!
  ```

---

## 3. Protocolo de Fallback Externo Paso a Paso (#22)
Si el entorno actual no dispone de renderizado directo de video con sincronización labial:
1. **Paso A:** Copiar el prompt maestro anterior en Midjourney o Flux para obtener la imagen base 9:16.
2. **Paso B:** Copiar el texto fonético en ElevenLabs (o alternativa open-source Edge-TTS) y exportar el archivo `.wav` / `.mp3`.
3. **Paso C:** Ingresar a **HeyGen**, **SadTalker** o **LivePortrait**:
   - Subir la imagen de "Valeria".
   - Subir el archivo de audio.
   - Activar la sincronización labial en alta fidelidad (*High-Res Talking Photo*).
4. **Paso D:** Importar el video renderizado a CapCut / Premiere para añadir subtítulos dinámicos y exportar en:
   - YouTube Shorts: MP4, 1080x1920, 45s.
   - Google Business Profile: MP4, 1080x1080 o 1080x1350, 28s, peso inferior a 75 MB.
