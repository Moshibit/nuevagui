# Ren'Py automatically loads all script files ending with .rpy. To use this
# file, define a label and jump to it from another file.

# Ren'Py also uses the following labels to show some of the special screens:
#     label main_menu_screen
#     label load_screen
#     label save_screen
#     label preferences_screen
#     label joystick_preferences_screen

# label _library_main_menu
# _save_screen / _save_screen_hook
# _load_screen / _load_screen_hook

##  wrapper de label > 00start.rpy y 00gamemenu.rpy

## Etiqueta quit ##############################################################
##
## Se ejecuta cada vez que el jugador sale del juego

# label quit:
#     return

# * Despedidas personalizadas por personaje: Hacer que el personaje activo en ese momento diga una frase de despedida diferente según su nivel de afecto o el estado de la historia antes de cerrar la ventana.
# * Negarse a cerrar (Terror / Meta): En juegos de terror psicológico, puedes hacer que al intentar cerrar el juego aparezca un diálogo donde el villano o una IA te diga "No puedes irte todavía" y te devuelva a la partida (usando return en lugar de renpy.quit()).
# * Autoguardado silencioso: Guardar datos críticos en persistent justo antes de que la aplicación se cierre por completo.


default persistent.primera_vez = True

label before_main_menu:
# Se ejecuta al antes del main menu

    # algo ocurre qye al correr las experiencias de inicio se queda pegada el cuadro de dialogo

    ## --- First Run --- # TODO: CAMBIAR NOMBRE
    if persistent.primera_vez:
        $ Start()()

    # aqui otras magias
    $ _preferences.afm_enable = False
    
    return 


# Se ejecuta cada vez que el juego va a entrar al menú principal (tanto al iniciar como al volver desde una partida).
# • Menú principal evolutivo: Puedes cambiar variables globales o persistentes para que el fondo, la música o los botones del menú principal cambien dinámicamente según el capítulo en el que se quedó el jugador, el final que sacó o la hora real del sistema (datetime).
# • Falso crasheo o cambio de identidad: Hacer que, tras un evento dramático en la historia, el jugador sea enviado aquí y el menú principal parezca de otro juego completamente distinto.


# label main_menu:
# Se ejecuta en lugar de la pantalla main menu

    #
    #return # NOTE: si se hace return salta a label start sin mostrar el menu.

#     Se ejecuta cada vez que el juego va a entrar al menú principal (tanto al iniciar como al volver desde una partida).
# • Menú principal evolutivo: Puedes cambiar variables globales o persistentes para que el fondo, la música o los botones del menú principal cambien dinámicamente según el capítulo en el que se quedó el jugador, el final que sacó o la hora real del sistema (datetime).
# • Falso crasheo o cambio de identidad: Hacer que, tras un evento dramático en la historia, el jugador sea enviado aquí y el menú principal parezca de otro juego completamente distinto.


# label enter_game_menu:
# # esta special label la encontré en el código fuente, no esta en la documentación

#     #
#     return


# label after_load:
# # Se ejecuta inmediatamente después de cargar una partida   
#     return

# • Parches retroactivos (Save-file patching): Si actualizas tu juego y añades una variable nueva o corriges un bug de una versión anterior, puedes comprobar aquí si la variable existe (if not hasattr(store, 'nueva_var'):) e inicializarla para no romper las partidas guardadas viejas de tus jugadores.
# • Eventos por "hacer trampa" (Save Scumming): Puedes guardar un contador en persistent cada vez que se toma una decisión importante. Si el jugador carga una partida anterior para cambiar su respuesta, after_load puede detectar la discrepancia entre el persistent y la partida cargada, haciendo que un personaje rompa la cuarta pared y le reclame por volver atrás en el tiempo.
# • Recapitulación automática: Mostrar un breve mensaje o pantalla de "Anteriormente en..." con un resumen de los objetivos actuales si ha pasado mucho tiempo (en tiempo real) desde la última vez que se guardó esa partida.


label before_load:
# Se ejecuta antes de cargar una partida 

    $ _preferences.afm_enable = False
    return


# label after_warp:
# # asd
#     return


# label hide_windows:
# # asd
#     return

# Secretos ocultos a simple vista: Puedes aprovechar esta etiqueta para mostrar elementos ocultos en el escenario 
# (pistas, fantasmas en el fondo, mensajes secretos) que solo aparecen cuando el jugador oculta los diálogos, y 
# volver a ocultarlos al salir de la etiqueta.