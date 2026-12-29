# Coloca el código defirst_run tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:

define e = Character("Eileen")

# --- Presistentes ---
default persistent.first_start = False
default persistent.first_run = True
default persistent.end_game = False

default persistent.unlocked_routes = set()
default persistent.after_story_unlocked = set()
default persistent.ends = set()

# Se establece en True desde el script del DLC.
default persistent.adult_dlc_installed = False

# Variable para controlar el contenido de la primera ejecución.
default persistent.first_run_completed = False # TODO: DELETE?

# --- Persistentes de splash
default persistent.chose_lang = False
default persistent.asked_accessibility = False


# --- Default ---
default is_new_game_plus = False

# Diccionarios para nombres más legibles
define route_titles = {
    "route_1": "Camino del Bosque",
    "route_2": "Camino del Río",
    "route_3": "Camino Seguro"
}

define after_titles = {
    "after_love": "Historia de Amor",
    "after_friendship": "Amistad Eterna"
}

# TODO POR DEFAULT las velocidad de avance de letras no debe estar al maximo

label end_chapter:
# Se ejecuta al finalizar capítulos (responsabilidad del programador hacer llamada)
    $ _preferences.afm_enable = False
    return


label title(message, subtitle=None):

    show screen title_screen(message, subtitle)
    with dissolve
    pause 2
    hide screen title_screen
    with dissolve

    return

label start:
    # Antes de iniciar aqui se hacen cambios
    $ _quit_slot = "quitsave"

label .fist_run_experience:
    # animación / bienvenida / guía / tutorial /
    if persistent.first_run: #TODO: Modificar, si se hace replay o se quiere no se activa
        "Este es el la experiencia exclusiva de la primera vez..."
        
        ## Fin de .first_run_experience
        #$ _history_list.clear()
        $ persistent.first_run = False
        # $ renpy.save_persistent()
        

# # --- 4.6. Label local: Experiencia narrativa de bienvenida (first run) ---
# label .narrativa_bienvenida:
#     if persistent.splash_narrativa_ok:
#         return

#     # --- RESTRICCIONES TEMPORALES ---
#     #[X] $ _history = False                # Desactivar historial
#     #[X] $ renpy.block_rollback()          # Bloquear rollback
#     #[X] $ _game_menu_screen = None        # Deshabilitar menú de juego (guardar/cargar)
#     #[X] $ quick_menu = False              # Ocultar menú rápido

#     # --- MINI-PRÓLOGO (contenido editable) ---
#     #[X] scene black
#     with dissolve
#     "Bienvenido a nombre_del_juego."
#     "Esta es una breve experiencia de introducción."
#     "Disfruta de tu estancia."
#     # Aquí se pueden añadir diálogos, imágenes, etc.

#     # --- RESTAURAR PREFERENCIAS ---
#     #[X] $ _history = True
#     #[X] $ _game_menu_screen = "save"      # Restaurar valor por defecto (o el que uses)
#     #[X] $ quick_menu = True
#     #[X] # Nota: renpy.block_rollback() solo bloquea hasta ese punto; el rollback
#     #[X] # vuelve a estar disponible para acciones posteriores.

#     $ persistent.splash_narrativa_ok = True
#     return



label .new_game_plus:
    # aqui van las magias para game plus # TODO: hacer los cambios 
    if is_new_game_plus:
        "Comienzas una nueva partida con ventajas especiales"

label .true_start:
# El juego comienza aquí.

    if not persistent.first_start:
        $ persistent.first_start = True
        "¡Bienvenido por primera vez!"
    else:
        "¡Bienvenido de nuevo!"

    # Muestra una imagen de fondo: Aquí se usa un marcador de posición por
    # defecto. Es posible añadir un archivo en el directorio 'images' con el
    # nombre "bg room.png" o "bg room.jpg" para que se muestre aquí.

    scene bg room

    # Muestra un personaje: Se usa un marcador de posición. Es posible
    # reemplazarlo añadiendo un archivo llamado "eileen happy.png" al directorio
    # 'images'.

    show eileen happy

    # Presenta las líneas del diálogo.

    e "Has creado un nuevo juego Ren'Py."

    e "Añade una historia, imágenes y música, ¡Y presentarlo al mundo!"


    "1"

    "2"

    "3"

    return # return temporal

    # label .prolog:
    #     # primera vez psa normal, segundo, se pregunta si se quiere ver ??????
    #     pass

    # label .common_rute:
    #     pass


    "Ruta común..."
    "Avanzas por la calle"

    menu choices_1:
        "Que ruta tomaré?"

        "Ir a la izquierda":
            "Elejiste ir a la izquerda"
            $ persistent.unlocked_routes.add("route_1")
            jump route_1

        "Ir a la derecha":
            "Elejiste ir a la derecha"
            $ persistent.unlocked_routes.add("route_2")
            jump route_2

        "Regresar a casa":
            "Decidiste no ir de aventura"
            $ persistent.unlocked_routes.add("route_3")
            jump route_3

label route_1:
    "Te adentras en un bosque misterioso."
    # ... Contenido  de la ruta ...
    $ persistent.ends.add("end_1")
    jump game_end

label route_2:
    "Llegas a un río cristalino."
    # ... Contenido  de la ruta ...
    $ persistent.ends.add("end_2")
    jump game_end

label route_3:
    "Regresas a casa seguro."
    # ... Contenido  de la ruta ...
    $ persistent.ends.add("end_3")
    jump game_end

label game_end:
    $ persistent.end_game = True

    $ renpy.unlink_save("quitsave")
    $ _quit_slot = None

    # Desbloquear after story si se cumplen condiciones
    if "end_1" in persistent.ends and "end_2" in persistent.ends:
        $ persistent.after_story_unlocked.add("after_love")
    
    if "end_3" in persistent.ends:
        $ persistent.after_story_unlocked.add("after_friendship")

    ".:. Fin del camino .:."

    return


# After stories
label after_love:
    "Historia romántica posterior al juego..."
    return

label after_friendship:
    "Historia de amistad posterior al juego..."
    return



################33
# ejemplo de save scumming  
#######################33
# default decision_tomada = False

# label escena_critica:
#     menu:
#         "Salvar al personaje":
#             $ decision_tomada = True
#             $ persistent.ya_decidio = True
#         "Abandonarlo":
#             $ decision_tomada = False
#             $ persistent.ya_decidio = True

# label after_load:
#     # Si en el archivo persistente consta que ya tomó una decisión,
#     # pero la partida cargada tiene la variable en False (porque cargó antes de elegir):
#     if persistent.ya_decidio and not decision_tomada:
#         "Narrador" "Crees que cargando la partida podrás cambiar lo que hiciste, ¿verdad?"
#     return
################################33
####################################3