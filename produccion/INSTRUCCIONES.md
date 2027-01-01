# Tanda semanal de «Concedido, pero…»

Cada lunes: 3 videos nuevos y programados.

## Preparar
    bash produccion/preparar.sh

## Crear
1. Elegir 3 temas nuevos (ver «Usados» abajo; no repetir deseos). Todo original: nada copiado de otros canales,
   marcas, canciones ni personajes ajenos. Humor para público general.
2. En `code/scripts.py`, añadir `V['NN-slug'] = _w(...)*3 + [OUTRO]`. **Sin INTRO** (desde la tanda del 4 de enero, para enganchar):
   la primera frase es ya el deseo, la más llamativa de las tres historias, y en menos de 8 segundos se ve la trampa.
   Duración 30-45 s. Variar cada video (escenarios, ritmo, tipo de giro, a veces 2 historias) para que no parezcan hechos en serie.
3. En un archivo nuevo `code/scenes_<letra>.py`, dibujar las escenas, con `SCENES.update` y `EXTRA_TAIL.update` (modelo: scenes_b.py).
4. `python3 produccion/voz.py NN-slug`  (reescribir las líneas marcadas REVISAR)
5. `python3 produccion/vista.py NN-slug`  y mirar la hoja: textos cortados, cosas tapadas, símbolos que no se dibujan.
6. `python3 produccion/code/render.py NN-slug <carpeta>`  y comprobar que el mp4 se decodifica.
7. Copiar el mp4 a la raíz del repositorio, commit y push a la rama `videos`.

## Programar (Metricool, zona Europe/Madrid)
- Mirar antes `getScheduledPosts`: no duplicar, y no poner dos videos el mismo día en la misma red.
- Huecos: los siguientes miércoles, jueves y viernes libres de cada red. Instagram 10:00, YouTube 16:00, TikTok 18:00.
- Instagram: instagramData type REEL, showReelOnFeed true, isAiGenerated true.
- media: https://raw.githubusercontent.com/Concedidopero/concedidopero-videos/videos/<archivo>.mp4
- YouTube: type short, privacy public, category COMEDY, madeForKids false, isAiGeneratedContent true; texto con #Shorts.
- TikTok: privacyOption PUBLIC_TO_EVERYONE, isAigc true.
- Texto: «Pidió … <emoji> <pregunta al público> #concedidopero #animacion + 3 etiquetas del tema».
- Si Metricool rechaza por el límite del plan, no insistir: avisar.

## Usados (añadir los nuevos al terminar)
1 no tener sueño / tener razón / ser millonario · 2 domingo eterno / sin lunes / vacaciones de por vida
3 batería infinita / ser rápida / mente del gato · 4 oír la verdad / que no le mientan / secretos del barrio
5 sin colas / aparcamiento / paquetes al instante · 6 volar / ser invisible / detener el tiempo

Numeración de boletos usada: 0042-0083. El siguiente video es el 07.
