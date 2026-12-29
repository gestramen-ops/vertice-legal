# FICHA MAESTRA DE IDENTIDAD: AVATAR LATINO HIPERREALISTA
**Especialista #8: Especialista en Avatares Hiperrealistas con Consistencia Visual y de Voz**

---

## 1. Identidad Principal: "Valeria Mendoza" (Consultora Senior)
- **Rol:** Asesora Inmobiliaria y Especialista en Gestión Hereditaria en Venezuela.
- **Rango Etario:** 32 - 35 años.
- **Perfil Étnico y Rasgos:** Latina (tez trigueña clara / cálida, cabello castaño oscuro ondulado recogido o semirecogido elegante, ojos castaños expresivos y empáticos, facciones armónicas y profesionales).
- **Vestuario:**
  - *Segmento Diáspora y Familias:* Blazer azul marino o verde oliva sobre blusa blanca de seda, sin estampados distractores. Accesorios discretos (aretes pequeños dorados).
  - *Segmento Corporativo e Inversionistas:* Traje sastre gris marengo o negro, cuello camisero impecable.
- **Entorno / Fondo (Background):**
  - Oficina moderna y luminosa con desenfoque de campo suave (bokeh), librero sutil, planta verde y fondo arquitectónico sobrio. Iluminación tipo softbox de 3 puntos (Key light, Fill light, Rim light sutil).

---

## 2. Identidad Secundaria: "Carlos Arismendi" (Consultor Corporativo y Legal)
- **Rol:** Abogado Consultor Inmobiliario y Corporativo.
- **Rango Etario:** 38 - 42 años.
- **Perfil Étnico y Rasgos:** Latino (tez morena clara, cabello corto pulcro ligeramente entrecano en sienes, mirada firme, cálida y de alta credibilidad).
- **Vestuario:** Camisa blanca o azul celeste, corbata sobria (para empresas) o blazer sport sin corbata (para diáspora).

---

## 3. Perfil de Voz y Fonética
- **Acento:** Español latino neutro con calidez venezolana profesional (sin localismos excesivos, dicción clara y modulada).
- **Tono y Cadencia:** 
  - Tono medio, seguro, pausado y tranquilizador (crucial para tratar dolores sucesorales y miedos a estafas).
  - Marcadores de pausa `[pausa 0.5s]` antes de llamados a la acción o datos clave.
- **Parámetros TTS (ElevenLabs / Edge-TTS):**
  - *Stability:* 0.65 - 0.70
  - *Clarity / Similarity:* 0.85
  - *Style Exaggeration:* 0.00 - 0.05 (máxima naturalidad documental).

---

## 4. Parámetros de Continuidad y Fallback (Especialista #22)
- **Seed Fija Midjourney / SDXL:** `--seed 4829104 --v 6.1 --style raw`
- **Prompt Maestro de Referencia Visual:**
  ```text
  hyperrealistic portrait of a professional 34-year-old Venezuelan female real estate and legal consultant, warm light-brown complexion, dark brown wavy hair in elegant low ponytail, warm expressive eyes, wearing modern navy blue blazer over white silk blouse, subtle golden stud earrings, sitting in a contemporary bright office with blurred warm architectural background, natural cinematic lighting, 8k resolution, shot on 85mm lens f/1.8, photorealistic, ultra-detailed --ar 9:16 --seed 4829104 --v 6.1 --style raw
  ```
- **Flujo de Fallback Externo:**
  1. Generación de base visual fija vía Midjourney / Flux.
  2. Generación de audio con marcas fonéticas en ElevenLabs.
  3. Sincronización labial mediante HeyGen / SadTalker / LivePortrait.
  4. Postproducción y subtitulado en CapCut / Premiere.
