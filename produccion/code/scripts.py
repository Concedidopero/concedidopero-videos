# (scene, voice, spoken text, caption text if different)  *word* = highlighted in captions
INTRO=('intro','N','En esta ventanilla, todo deseo se cumple. La letra pequeña, también.','En esta ventanilla todo deseo se cumple. La *letra* *pequeña,* también.')
OUTRO=('outro','N','En esta ventanilla, todo deseo se cumple. ¿Cuál pedirías tú?','En esta ventanilla todo deseo se cumple. ¿Cuál pedirías *tú?*')
V={
'01-pidio-no-volver-a-tener-sueno':[INTRO,
 ('nico_ask','N','Nico pidió no volver a tener sueño.',None),
 ('nico_ok','C','¡Concedido!',None),
 ('nico_fine','N','La letra pequeña decía: sueños incluidos.','La letra pequeña decía: *sueños* *incluidos.*'),
 ('nico_night','N','Ahora tiene toda la noche libre, y nada con qué soñar.',None),
 ('marta_ask','N','Marta quiso que todos le dieran la razón.',None),
 ('marta_ok','C','¡Concedido!',None),
 ('marta_fine','N','Letra pequeña: aunque no la tenga.','Letra pequeña: *aunque* *no* *la* *tenga.*'),
 ('marta_q','N','Marta preguntó: ¿me corto yo sola el flequillo?',None),
 ('marta_yes','N','Y todo el mundo gritó: ¡Claro que sí!','Y todo el mundo gritó: ¡*Claro* *que* *sí!*'),
 ('eva_ask','N','Don Evaristo lo había visto todo. Así que pidió ser millonario. ¡Y sin letra pequeña!',None),
 ('eva_ok','C','¡Concedido!',None),
 ('eva_big','N','Y se la escribió bien grande: millonario, en deudas.','Y se la escribió bien grande: millonario... en *deudas.*'),
 OUTRO],
'02-pidio-un-domingo-infinito':[INTRO,
 ('lola_ask','N','Lola pidió que el domingo no acabara nunca.',None),
 ('lola_ok','C','¡Concedido!',None),
 ('lola_fine','N','La letra pequeña: a las siete de la tarde.','La letra pequeña: a las *siete* de la tarde.'),
 ('lola_stuck','N','Ahora vive para siempre en ese bajón del domingo por la tarde.',None),
 ('bruno_ask','N','Bruno, más listo, pidió que desaparecieran los lunes.',None),
 ('bruno_ok','C','¡Concedido!',None),
 ('bruno_fine','N','Letra pequeña: ahora los martes se llaman lunes.','Letra pequeña: ahora los martes se llaman *lunes.*'),
 ('bruno_cry','N','Y encima, la semana le dura igual de larga.',None),
 ('pilar_ask','N','Doña Pilar no iba a caer. Pidió vacaciones para toda la vida.',None),
 ('pilar_ok','C','¡Concedido!',None),
 ('pilar_fine','N','Toda la vida, de una mosca.','Toda la vida... de una *mosca.*'),
 ('pilar_fly','N','Las disfrutó muchísimo. Los veintiocho días.','Las disfrutó muchísimo. Los *28* días.'),
 OUTRO],
'03-pidio-una-bateria-infinita':[INTRO,
 ('teo_ask','N','Teo pidió que su móvil nunca se quedara sin batería.',None),
 ('teo_ok','C','¡Concedido!',None),
 ('teo_fine','N','La letra pequeña: la energía la pones tú.','La letra pequeña: la energía la pones *tú.*'),
 ('teo_crank','N','Desde entonces no ha soltado la manivela.','Desde entonces no ha soltado la *manivela.*'),
 ('sara_ask','N','Sara pidió ser la más rápida del mundo.',None),
 ('sara_ok','C','¡Concedido!',None),
 ('sara_fine','N','Letra pequeña: en todo.','Letra pequeña: en *todo.*'),
 ('sara_old','N','Ayer cumplió veinte años. Hoy ya tiene noventa.','Ayer cumplió veinte años. Hoy ya tiene *noventa.*'),
 ('ramon_ask','N','Ramón solo quería una cosa: leer la mente de su gato.',None),
 ('ramon_ok','C','¡Concedido!',None),
 ('ramon_fine','N','Letra pequeña: y ya no podrás dejar de oírlo.','Letra pequeña: y ya no podrás *dejar* de oírlo.'),
 ('ramon_cat','N','Comida. Comida. Comida. Comida. Comida.','*Comida.* Comida. *Comida.* Comida. *Comida.*'),
 OUTRO],
}

def _w(p, ask, fine_say, fine_cap, *tail):
    return [(p+'_ask','N',ask,None), (p+'_ok','C','¡Concedido!',None), (p+'_fine','N',fine_say,fine_cap)]+[(s,'N',t,c) for s,t,c in tail]

V['04-pidio-que-le-dijeran-la-verdad'] = [INTRO]+_w('julia','Laura pidió que todo el mundo le dijera la verdad.',
      'Letra pequeña: toda la verdad.','Letra pequeña: *toda* la verdad.',
      ('julia_truth','Y nadie se ha guardado nada.','Y nadie se ha guardado *nada.*'))+_w('paco','Paco pidió que nadie pudiera mentirle.',
      'Letra pequeña: por si acaso, nadie te hablará.','Letra pequeña: por si acaso, *nadie* te hablará.',
      ('paco_alone','Lleva un año conversando con una planta.','Lleva un año conversando con una *planta.*'))+_w('reme','Doña Remedios pidió saber todos los secretos del barrio.',
      'Letra pequeña: también los que hablan de ti.','Letra pequeña: también los que hablan de *ti.*',
      ('reme_read','No ha vuelto a salir de casa.','No ha vuelto a salir de *casa.*'))+[OUTRO]

V['05-pidio-no-volver-a-hacer-cola'] = [INTRO]+_w('oscar','Óscar pidió no volver a hacer cola nunca.',
      'Letra pequeña: siempre serás el primero.','Letra pequeña: siempre serás el *primero.*',
      ('oscar_open','Así que ahora le toca abrir. Todos los días, a las seis.','Así que ahora le toca *abrir.* Todos los días, a las *6.*'))+_w('nuria','Elena pidió tener siempre sitio para aparcar.',
      'Letra pequeña: a veinte kilómetros de donde vas.','Letra pequeña: a *20* *kilómetros* de donde vas.',
      ('nuria_walk','Eso sí, nunca ha estado tan en forma.','Eso sí, nunca ha estado tan en *forma.*'))+_w('ansel','Anselmo pidió que sus paquetes llegaran al instante.',
      'La letra pequeña no dice dónde.','La letra pequeña no dice *dónde.*',
      ('ansel_box','Todos le caen en la cabeza. Y acaba de pedir un piano.','Todos le caen en la cabeza. Y acaba de pedir un *piano.*'))+[OUTRO]

V['06-pidio-poder-volar'] = [INTRO]+_w('ivan','Iván pidió poder volar.',
      'Letra pequeña: aterrizar no está incluido.','Letra pequeña: *aterrizar* no está incluido.',
      ('ivan_sky','Desde el martes saluda a los aviones.','Desde el martes saluda a los *aviones.*'))+_w('carla','Carla pidió ser invisible.',
      'Letra pequeña: solo cuando nadie mira.','Letra pequeña: solo cuando *nadie* mira.',
      ('carla_hide','Así que nunca ha podido comprobarlo.','Así que nunca ha podido *comprobarlo.*'))+_w('tomas','Tomás pidió detener el tiempo.',
      'Letra pequeña: el tuyo también.','Letra pequeña: el *tuyo* también.',
      ('tomas_frozen','Desde entonces no tiene ninguna prisa.','Desde entonces no tiene ninguna *prisa.*'))+[OUTRO]
