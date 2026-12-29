# Ren'Py automatically loads all script files ending with .rpy. To use this
# file, define a label and jump to it from another file.


# label splashscreen:
## Se ejecuta al iniciar el juego, antes de llegar al menú principal.

    # Elegir idionma una sola vez
    # Accesibilidad una sola vez
    # desarroladores
    # creditos del motor
    # publisher
    # discliamers 
    # verificación edad y si dlc esta activado una sola vez
    # Experiencia first run una sola vez
    # titulo del juego (opcional)

    # --- 1. SELECCIÓN DE IDIOMA (UNA SOLA VEZ) --- TODO:
    # if not persistent.chose_lang:
    #     call screen language_selection_screen
    #     $ persistent.chose_lang = True

    # --- 2. ACCESIBILIDAD (UNA SOLA VEZ) --- # TODO:
    # if not persistent.asked_accessibility:
    #     scene black
    #     "¿Deseas configurar las opciones de accesibilidad ahora?"
    #     extend "Puedes ajustar el tamaño del texto, activar la lectura por voz y más."
        
    #     menu:
    #         "Sí, abrir opciones de accesibilidad":
    #             # Abre el menú nativo de accesibilidad de Ren'Py.
    #             $ renpy.run(Preference("accessibility menu"))
            
    #         "No, continuar":
    #             pass
        
    #     $ persistent.asked_accessibility = True

    # # --- 3. DESARROLLADORES ---
    # show screen title_screen("Un Juego de NOMBRE_DEL_ESTUDIO", subtitle="presenta")
    # with dissolve 
    # pause(1.0)
    # hide screen title_screen
    # with dissolve

    # # --- 4. CRÉDITOS DEL MOTOR ---
    # show screen title_screen("Creado con Ren'Py", subtitle="© 2004-2026 Tom Rothamel")
    # with dissolve 
    # pause(1.0)
    # hide screen title_screenSS
    # with dissolve

    # ----------------------------------------------------------------------------
    # # --- FASE 2.5: SELECCIÓN DE IDIOMA (SOLO LA PRIMERA VEZ) ---
    # if not persistent.chose_lang:
    #     # Llama a la pantalla de selección de idioma.
    #     call screen language_selection_screen
    #     # Marca que el jugador ya eligió un idioma.
    #     $ persistent.chose_lang = True

    # # --- FASE 0: LÓGICA DE VERIFICACIÓN DE EDAD (SOLO SI EL DLC ESTÁ ACTIVO) ---
    # # Se comprueba la variable persistente Y la existencia del archivo marcador del DLC.
    # if persistent.adult_dlc_installed and renpy.loadable("dlc/adult_enabled.flag"):
        
    #     # Lógica de verificación de edad proporcionada.
    #     $ age_lower, age_upper = renpy.get_user_age()

    #     if age_upper < 18:
    #         # El usuario es menor de 18 años con certeza. Acceso denegado.
    #         jump under_18_screen
    #     elif age_lower >= 18:
    #         # El usuario es mayor de 18 años con certeza. Acceso permitido.
    #         jump bypass_age_check
    #     else:
    #         # El rango de edad no es concluyente. Se solicita verificación manual.
    #         jump age_check

    # # Si el DLC no está activo, o la plataforma no soporta la verificación de edad,
    # # se continúa al juego con normalidad sin contenido adulto.

    # # ---

    # # --- FASE 1: DISCLAIMERS Y ADVERTENCIAS INICIALES ---
    # scene black
    # with Pause(0.5)

    # # Disclaimer de obra de ficción y contenido general.
    # "{size=+4}{b}AVISO IMPORTANTE{/b}{/size}\n\n"
    # # extend "{i}Este es un trabajo de ficción. Cualquier parecido con la realidad es pura coincidencia.{/i}\n\n"
    # # extend "Este juego puede contener temas sensibles como {b}[[TEMAS_SENSIBLES, EJ. VIOLENCIA, TRAUMAS, ETC.]{/b}.\n"
    # # extend "Se recomienda discreción del jugador."
    # with Pause(3.0)

    # if persistent.adult_dlc_installed and renpy.loadable("dlc/adult_enabled.flag"):
    #     "{size=+4}{b}ADVERTENCIA DE CONTENIDO ADULTO{/b}{/size}\n\n"
    #     extend "Este juego contiene material explícito para audiencias maduras.\n"
    #     extend "Todos los personajes son adultos y las situaciones son ficticias."
    #     with Pause(4.0)
# -----------------------------------------------------------------------------------------

# ADVERTENCIA DE CONTENIDO ADULTO

# Este videojuego contiene material explícito de naturaleza erótica, desnudez y temas para audiencias maduras.
# Al continuar, usted confirma y declara que:
#     Es mayor de 18 años (o la edad de mayoría legal en su jurisdicción) y que el acceso a este tipo de contenido es legal en su lugar de residencia.
#     Todas las situaciones son ficticias. La totalidad de los personajes, eventos y diálogos son producto de la ficción. Cualquier parecido con personas reales, vivas o muertas, es pura coincidencia.
#     Todos los personajes son adultos. Todos los personajes que aparecen en este juego, incluyendo cualquier representación de ellos en escenas de naturaleza sexual, tienen 18 años o más.
#     No se ha utilizado a personas reales. Ninguna persona real fue utilizada, fotografiada o filmada en la creación de este software. Todo el contenido gráfico es de naturaleza artística y digital.
# Si usted es menor de edad, o si este tipo de contenido no es legal en su jurisdicción, por favor, abandone el juego ahora.


    # # Créditos del motor (obligatorio por la licencia de Ren'Py).
    # scene black
    # "{b}Motor de Juego{/b}\n\n"
    # # extend "Creado con {b}Ren'Py {renpy.version_string}{/b}\n"
    # # extend "© 2004-2026 Tom Rothamel y colaboradores.\n"
    # # extend "Visita {a=https://www.renpy.org}www.renpy.org{/a} para más información."
    # with Pause(3.0)

    # # Disclaimer de marcas registradas y derechos de autor.
    # scene black
    # "{size=+2}Créditos y Propiedad Intelectual{/size}\n\n"
    # extend "Ren'Py® es una marca registrada de Tom Rothamel.\n"
    # extend "Todos los personajes, escenarios y situaciones son propiedad de {b}[[NOMBRE_DEL_ESTUDIO/AUTOR]{/b}.\n"
    # extend "Queda prohibida la redistribución no autorizada de este material."
    # with Pause(3.0)

    # # 2. Nota breve de redirección
    # scene black
    # "{i}Para ver los créditos completos, los disclaimers legales y la información del motor, visita la pantalla \"About\" en el menú principal.{/i}"

    # # --- FASE 2: CONTENIDO ÚNICO DE LA PRIMERA EJECUCIÓN ---
    # if not persistent.first_run_completed:
    #     # TODO: colocar
    #     # Aquí puedes colocar una secuencia jugable, un tutorial interactivo,
    #     # una introducción especial o una pantalla de selección de idioma.
    #     # Ejemplo: una pequeña escena cinemática o un minijuego.
    #     call screen first_run_experience  # Llama a una screen personalizada.
        
    #     # Marca la primera ejecución como completada.
    #     $ persistent.first_run_completed = True

    # return

####### lo que quiero controlar       $ config.rollback_enabled = False

    # Antes #- ----------------------------
    ## PARTIR DE AQUI SE IMPIDE EL AVANCE POR CLICK
    ## las interaciones del jugador estan limitadas a menus de eleeciones y entradas de texto
    # python:
    #     renpy.dynamic("quick_menu", "_skipping", "_rollback", "_dismiss_pause")
    #     quick_menu = False # Oculta el quick menu
    #     _skipping = False # impide hacer skipping salto [usando Ctrl]
    #     _rollback = False # no se puede usar el retroceso
    #     _dismiss_pause = False # el jugador no puede cortar tranciciones o pausas

        ## Renpy se encarga de:
        ## _history = False # No genera registro en el historial
        ## _autosave = False # no ocurran los autosaves
        ## _game_menu_screen = None # No se puede entrar el menu del juego

    # Despues # ---------------------------

        ## Código ---------------------------------------------------------------------
    ## puedes ejecutar otras cosas. como progreso en tiempo real sin estar activo
    ## el juego

    # CODE

    # -------------------------------------------------------------------------
    # ------ sacar de aqui, llevar splash label o pre main menu label -----------
    # TODO Agregar un mensaje aleatoreo tipo mine craft
    # pero esto mejor en la label splash
    #python:
    #    sml = len(screen_message) - 1
    #    rand_num = renpy.random.randint(0, sml)
    #    rand_text = screen_message[rand_num]

    # esto des de una pantalla aqui esto debe cambiar por algo equivalente para
    # que se vea el mensaje en el truecenter
    #vbox:
    #    xalign 0.0 yalign 0.0
    #    xoffset 15 yoffset 15
    #    spacing 15
    #    ## TODO elegir cual estos dos text es mejor
    #    text "[rand_text!t]": # text rand_t: # TODO esto debe cambiarse por ' personaje "mensaje" '
    #        size 30
    #        color "ffffff"
    #        outlines [ (1, "#000000", 0, 0) ]
    # --------------------------------------------------------------------------
    # $ renpy.save_persistent()


# LO QUE OCURRE ANTES DURANTE Y DESPUES DE SPLAHSSCREEN

    # $ renpy.block_rollback()

    # $ _old_game_menu_screen = _game_menu_screen
    # $ _game_menu_screen = None
    # $ _old_history = _history
    # $ _history = False

    # python hide:
    #     for i in config.main_menu_stop_channels:
    #         renpy.music.stop(channel=i, fadeout=0.0)

    # if renpy.has_label("splashscreen") and (not _restart) and (not renpy.os.environ.get("RENPY_SKIP_SPLASHSCREEN", None)):
    #     call _splashscreen from _call_splashscreen_1

    # $ _game_menu_screen = _old_game_menu_screen
    # $ del _old_game_menu_screen
    # $ _history = _old_history
    # $ del _old_history

    # $ renpy.block_rollback()





# --- LABELS DE SOPORTE PARA LA VERIFICACIÓN DE EDAD ---

# label under_18_screen:
#     scene black
#     "{size=+4}ACCESO DENEGADO{/size}\n\n"
#     extend "Lo sentimos, este contenido no está disponible para menores de 18 años."
#     with Pause(5.0)
    
#     # Cierra el juego o vuelve al menú principal.
#     $ renpy.quit()
#     return

# label bypass_age_check:
#     # La plataforma confirmó que el usuario es mayor de edad.
#     # Aquí puedes registrar el evento o simplemente continuar.
#     $ persistent.age_verified_by_platform = True
#     return

# label age_check:
#     # Pantalla para que el usuario introduzca su fecha de nacimiento o confirme su edad.
#     # Debes crear la screen "age_verification_screen" en tu proyecto.
#     call screen age_verification_screen
    
#     # La screen debe devolver True si el usuario confirma ser mayor de edad.
#     if _return == True:
#         $ persistent.age_verified_manually = True
#         return
#     else:
#         jump under_18_screen


# • Introducción interactiva o jugable: En lugar de un simple logo estático, puedes poner una escena jugable corta, un minijuego o una cinemática que varíe según el progreso guardado en persistent.
# • Comprobación de archivos externos (Meta-juego): Puedes usar Python para leer archivos del sistema del jugador (como en Doki Doki Literature Club o OneShot), cambiar el título de la ventana (config.window_title) o modificar el splashscreen si detecta que el jugador ya terminó el juego o borró algún archivo.
# • Aviso de contenido dinámico: Mostrar advertencias de contenido sensible con botones para activar o desactivar filtros (como sangre o luces parpadeantes) antes de que cargue la interfaz principal.

# # selector de contenido

# ✨ Otros Disclaimers y Elementos para el Splashscreen

# Además de los legales, puedes incluir otros avisos y contenidos para mejorar la experiencia y la transparencia:
# Disclaimers Adicionales

#     Advertencia de "Obra de Ficción": Un recordatorio general de que todo es ficticio, independientemente del contenido adulto. "Este es un trabajo de ficción. Cualquier parecido con la realidad es pura coincidencia."
#     Advertencia de Disparadores (Trigger Warnings): Si tu juego trata temas sensibles como violencia, abuso, autolesión, etc., es una buena práctica listarlos. Puedes hacerlo en una pantalla aparte o en el texto del disclaimer principal.
#     Disclaimer de Licencia de Contenido de Terceros: Si usas música, arte o fuentes de otros creadores, es importante acreditar la licencia (por ejemplo, Creative Commons) y al autor.
#     Aviso de "Fair Use" (Uso Justo): Si tu juego es una parodia o hace referencias a obras con derechos de autor, un aviso de que dicho uso se ampara en la doctrina del "Fair Use" (especialmente relevante en EE. UU.).
#     Disclaimer de Exactitud Legal: Un aviso de que el jugador es responsable de verificar que el contenido es legal en su país antes de jugar.

# Otros Contenidos para el Splashscreen

#     Logos de Empresas/Estudios: Los logotipos de tu estudio, del motor (Ren'Py) y de cualquier colaborador. Pueden mostrarse con animaciones (fundidos, zooms).
#     Créditos de Motor y Herramientas: Un texto que diga "Creado con Ren'Py" y quizás mencione otras herramientas importantes (Daz3d, Photoshop, etc.).
#     Pantalla de "Consejos" o "Did You Know?": Mientras se carga el juego, puedes mostrar una pantalla con curiosidades sobre el desarrollo o la historia.
#     Agradecimientos Especiales: Un espacio para agradecer a patrocinadores de Kickstarter/Patreon, beta testers o contribuidores clave.
#     Verificación de Consentimiento: En lugar de solo un disclaimer pasivo, puedes requerir una acción del jugador, como hacer clic en un botón de "Acepto" o marcar una casilla de verificación para confirmar que ha leído y entendido las advertencias.
#     Selector de Contenido (Content Toggle): Una pantalla que permita al jugador activar o desactivar ciertos tipos de contenido (por ejemplo, violencia excesiva o escenas explícitas) antes de comenzar.
#     Mini-juego o Interacción Única: Como ya tenías planeado, una pequeña escena interactiva o un tutorial que solo se muestra la primera vez que se abre el juego.



# =============================================================================
# SISTEMA DE SPLASHSCREEN Y FIRST RUN
# -----------------------------------------------------------------------------
# Toda la lógica reside en el label global "splashscreen".
# Las secciones internas se gestionan con labels locales (label .nombre).
# El selector de idioma se inspira en el launcher de Ren'Py.
# =============================================================================

# --- 1. CONFIGURACIÓN Y VARIABLES EDITABLES --------------------------------

## @Config: Activa/desactiva el DLC para adultos.
## Cambia a True solo si el DLC está realmente instalado y disponible.
# [X]define DLC_ADULTO_INSTALADO = False


## @Config: Textos de los disclaimers esenciales (editables).

define COPYRIGHT_TEXT = _("© 20xx estudio_test. Todos los derechos reservados.")

define FICTION_TEXT = _("""[config.name] es una obra de ficción. Personajes, lugares, eventos, opiniones y situaciones son ficticios o ficcionalizados. Cualquier parecido con personas, grupos, instituciones o hechos reales es mera coincidencia y no debe interpretarse como identificación, difamación ni representación de la realidad.""")
define CONTENT_TEXT = _("""Advertencia de contenido: esta obra puede incluir violencia, muerte, abuso, acoso, trauma, trastornos mentales, autolesión o suicidio, consumo de sustancias, lenguaje soez y otras situaciones potencialmente angustiosas, presentadas de forma explícita, implícita o sugerida. Se recomienda discreción a personas sensibles.""")
define ADULT_CONTENT_TEXT = _("""Esta obra puede incluir contenido sexual, desnudez, lenguaje explícito y escenas de intimidad. Todo personaje que participe en actos sexuales es mayor de edad (18+). La obra no contiene ni promueve contenido sexual con menores ni sexualización de menores; cualquier ambigüedad debe entenderse como no intencional y referida a personajes adultos.""")
define ADULT_WARNING_TEXT = _("Si no eres mayor de edad, no debes acceder a este contenido.")

define TEXTWALL_DISCLAIMER = _("""DESCARGO DE RESPONSABILIDAD Y ADVERTENCIA DE CONTENIDO — [config.name]

Este descargo de responsabilidad se aplica a la visual novel [config.name], desarrollada/distribuida por [build.developer], incluidas sus versiones oficiales, traducciones, parches, actualizaciones, material promocional y contenido adicional. Al acceder, instalar, ejecutar o consumir la obra, la persona usuaria declara haber leído y aceptado este aviso. Si no está de acuerdo, debe abstenerse de utilizar la obra.

1. Obra de ficción.
[config.name] es una obra de ficción interactiva. Personajes, nombres, diálogos, lugares, organizaciones, eventos, relaciones, opiniones, culturas, instituciones y situaciones son ficticios o han sido ficcionalizados. Cualquier parecido con personas reales, vivas o fallecidas, empresas, grupos, instituciones, religiones, países o hechos reales es mera coincidencia y no debe interpretarse como identificación, difamación, acusación ni representación de la realidad. La obra no pretende describir ni juzgar hechos reales.

2. Opiniones de los personajes.
Las opiniones, creencias, valores, decisiones y conductas expresadas por los personajes pertenecen a esos personajes ficticios y no necesariamente reflejan las del autor, desarrollador, distribuidor, traductor o personal involucrado. Su inclusión forma parte del relato y no constituye respaldo, aprobación ni recomendación.

3. Contenido perturbador y violencia.
La obra puede contener violencia física, psicológica o sexual; sangre; muerte; tortura; abuso; acoso; secuestro; guerra; discriminación; humillación; trauma; trastornos mentales; autolesión o suicidio; consumo de drogas, alcohol o tabaco; lenguaje soez; y otras situaciones potencialmente angustiosas o desencadenantes. Estas escenas pueden ser explícitas, implícitas, gráficas o sugeridas. Se recomienda discreción a personas sensibles o con antecedentes personales relacionados con estos temas.

4. Contenido sexual y edad de los personajes.
La obra puede incluir contenido sexual, desnudez, lenguaje explícito, situaciones de carácter erótico o escenas de intimidad. Todo personaje que participe en actos sexuales explícitos o implícitos es mayor de edad, esto es, tiene 18 años o más. La obra no contiene ni promueve contenido sexual con menores de edad, ni sexualización de menores. Cualquier apariencia juvenil, estilización, rasgo físico o ambigüedad narrativa debe interpretarse dentro de la ficción y no como representación de una persona menor de edad en contextos sexuales. Si alguna escena pudiera generar duda razonable al respecto, debe entenderse que se trata de personajes adultos y de una ambigüedad no intencional; la obra no busca normalizar ni sugerir lo contrario.

5. No apología ni promoción.
La obra no hace apología, glorificación, promoción ni normalización de violencia, abuso, explotación, discriminación, delitos, relaciones no consentidas, autolesión, trastornos mentales, consumo ilegal de sustancias ni de ninguna conducta ilegal o éticamente reprobable. Dichos actos, cuando aparecen, se presentan como recursos narrativos y no como modelos de conducta. El autor y los responsables de la obra condenan expresamente tales actos en la vida real. La ficción no es un manual, consejo, instrucción ni recomendación.

6. Decisiones del jugador.
Las elecciones, rutas, finales y acciones disponibles dentro de la obra son mecánicas narrativas. Que el jugador pueda seleccionar una conducta no significa que la obra la apruebe. Los finales malos, personajes moralmente cuestionables o decisiones reprobables forman parte de la ficción y no deben imitarse.

7. Público objetivo y clasificación.
La obra está dirigida a personas adultas o a público maduro según la clasificación indicada por la plataforma, tienda o distribuidor. No está destinada a menores de edad ni a personas que no puedan comprender o tolerar su contenido. Si la obra se distribuye en una plataforma con clasificación por edades, prevalece la clasificación y las normas de esa plataforma. La persona usuaria es responsable de verificar la aptitud del contenido según su edad, jurisdicción y sensibilidad.

8. Sin asesoría profesional.
Nada de lo contenido en la obra constituye asesoría legal, médica, psicológica, psiquiátrica, financiera, religiosa, política o de cualquier otra índole. Si la persona usuaria atraviesa una situación personal difícil, debe buscar ayuda profesional adecuada. La obra no sustituye tratamiento ni orientación profesional.

9. Responsabilidad de uso.
El uso de la obra es responsabilidad exclusiva de la persona usuaria. El desarrollador, distribuidor, traductores, colaboradores y plataformas no garantizan que la obra sea apta para todos los públicos ni se responsabilizan por interpretaciones, decisiones, conductas o daños derivados del consumo, interpretación o imitación del contenido. La persona usuaria asume los riesgos asociados a contenido sensible.

10. Modificaciones, traducciones y contenido no oficial.
Este descargo se refiere a la versión oficial de la obra. Mods, parches, traducciones no oficiales, ediciones modificadas, redistribuciones o contenidos de terceros no están necesariamente autorizados ni supervisados, y sus responsables no representan al desarrollador ni al distribuidor. La persona usuaria debe verificar la legalidad y seguridad de dichos contenidos.

11. Derechos y contacto.
La obra y sus elementos están protegidos por las normas de propiedad intelectual aplicables. Este aviso no concede derechos sobre la obra. Para reportar contenido, errores, inquietudes o solicitudes relacionadas con clasificación, accesibilidad o seguridad, debe contactarse con [build.contact] o [build.email]. Este descargo puede actualizarse; la versión vigente será la publicada por el responsable de la obra.

Aceptación.
Al continuar, la persona usuaria confirma que es mayor de edad o cuenta con autorización y madurez suficiente según la legislación aplicable, que comprende que se trata de una obra de ficción con contenido potencialmente sensible, y que acepta consumirla bajo su propia responsabilidad. Si no acepta estas condiciones, debe cerrar y no utilizar la obra.""")

define DISCLAIMER_SUMMARY = _("""[config.name] es una obra de ficción. Personajes, lugares, eventos y opiniones son ficticios o ficcionalizados; cualquier parecido con la realidad es mera coincidencia.

Advertencia: puede incluir violencia, muerte, abuso, trauma, trastornos mentales, autolesión o suicidio, consumo de sustancias, lenguaje soez y otras situaciones sensibles. Puede incluir contenido sexual, desnudez e intimidad; todo personaje en actos sexuales es mayor de edad (18+) y no se promueve contenido sexual con menores ni sexualización de menores.

Los avisos completos ya fueron aceptados al primer inicio. Consultá el descargo íntegro en la sección Acerca de (About). Se recomienda discreción a personas sensibles.""")

## @Config: Créditos del motor y publisher (placeholder).
define CREDITS_PUBLISHER = _("publisher_name - año")
define CREDITS_DEVELOPER = _("Creditos de developrer")

## @Config: Updater
# URL base donde estará tu archivo updates.json
define UPDATE_URL = "https://tudominio.ext"

# Variable para recordar si hay actualización disponible en el menú
default hay_actualizacion = False

# --- 2. PERSISTENCIA INDEPENDIENTE (FIRST RUN) -----------------------------

default persistent.first_splash = True # splash completado por primera vez
default persistent.age_verified = False

# --- ?. Varaibles de splashscreen ------------------------------------------
default skip_splash = False

# --- 3. PANTALLAS REUTILIZABLES (SCREENS) ----------------------------------

screen popup_dialog(title, message=None, ok_text=_("Aceptar"), ok_action=Return(True), cancel_text=None, cancel_action=Return(False), time=None):
    # TODO: hacer mas bonita, similar a screen confirm. @ cambiar nombre
    modal True

    zorder 150

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 45
            #xmaximum 1100

            label title:
                style "confirm_prompt"
                xalign 0.5
                

            if message is not None:
                text message:
                    style "confirm_prompt_text"
                    xalign 0.5
                    justify True

            # CASO 1: Hay tiempo -> Se activa el timer y NO se muestran botones
            if time is not None:
                timer time action ok_action

            # CASO 2: No hay tiempo -> Se muestran los botones (1 o 2)
            else:
                hbox:
                    xalign 0.5
                    spacing 150

                    textbutton ok_text action ok_action

                    if cancel_text is not None:
                        textbutton cancel_text action cancel_action

    ## Clic derecho o escape responden "no".
    if time is None:
        if cancel_text is not None:
            key "game_menu" action cancel_action
        else:
            key "game_menu" action ok_action

    # XXXXXXXXXXXXXXXXXXXXXXxxxx ejemplo de uso
                # default persistent.aviso_aceptado = False

                # label splashscreen:

                #     if not persistent.aviso_aceptado:
                #         # CASO 2 (Sin tiempo -> Muestra botón(es))
                #         call screen popup_dialog(
                #             titulo="ADVERTENCIA DE CONTENIDO",
                #             mensaje="Este juego contiene escenas intensas. Al continuar confirmas que has leído este aviso.",
                #             fondo="images/bg_disclaimer.png",
                #             texto_aceptar="Aceptar",
                #             accion_aceptar=[
                #                 SetField(persistent, "aviso_aceptado", True),
                #                 Return(True)
                #             ]
                #         )
                #     else:
                #         # CASO 1 (Con tiempo -> Oculta botones automáticamente y cierra solo)
                #         call screen popup_dialog(
                #             titulo="ADVERTENCIA DE CONTENIDO",
                #             mensaje="Este juego contiene escenas intensas.",
                #             fondo="images/bg_disclaimer.png",
                #             tiempo=3.0
                #         )

                #     return
    # ZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZZzzz



## Pantalla base para mostrar texto centrado con fondo negro.
screen texto_centrado(titulo, subtitulo=None, tiempo=None):
    zorder 100
    #[x]add Solid("#000000")
    vbox:
        align (0.5, 0.5)
        spacing 20
        text titulo:
            font "DejaVuSans.ttf"
            size 60
            color "#ffffff"
            text_align 0.5
            xalign 0.5
        if subtitulo:
            text subtitulo:
                font "DejaVuSans.ttf"
                size 35
                color "#ffffff"
                text_align 0.5
                xalign 0.5
    if tiempo:
        timer tiempo action Return()

## Pantalla de selección de idioma (inspirada en el launcher).
# TODO: Mejorar
screen selector_idioma():
    modal True

    zorder 150
    
    #style_prefix ""
    
    # Variable de pantalla: idioma seleccionado temporalmente.
    # Se inicializa con la preferencia actual del jugador.
    default idioma_temp = _preferences.language
    
    python:
        idiomas_disponibles = scan_translations()
        # Salvaguarda: si por cualquier motivo la lista llega vacía,
        # caemos a None (None = idioma por defecto del juego).
        if not idiomas_disponibles:
            idiomas_disponibles = [(None, IDIOMA_ORIGEN_NOMBRE)]
        solo_un_idioma = len(idiomas_disponibles) <= 1
    
    add "gui/overlay/confirm.png"

    frame:
        background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
        padding gui.confirm_frame_borders.padding
        xalign 0.5
        yalign 0.5

        if solo_un_idioma:
            # No hay nada que elegir (solo None o lista vacía).
            # Aplicamos el idioma por defecto y salimos sin mostrar UI.
            timer 0.1 action [Language(None), Return()]
        else:
            vbox:
                align (0.5, 0.5)
                spacing 25
                
                label _("Selecciona tu idioma"):
                    xalign 0.5
                
                null height 20
                
                # Lista de idiomas: el seleccionado se resalta en amarillo.
                viewport:
                
                    xsize 300
                    ysize 400
                    xalign 0.5
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    arrowkeys True
                    side_xalign 1.0
                    vscrollbar_unscrollable "hide"

                    vbox:
                        spacing 4
                        xfill True
                
                        for lang_id, lang_name in idiomas_disponibles:
                            textbutton lang_name:
                                action SetScreenVariable("idioma_temp", lang_id)
                                text_font "DejaVuSans.ttf"
                                text_size 30
                                text_color ("#ffff00" if idioma_temp == lang_id else "#ffffff")
                                text_hover_color "#ffff00"
                                xalign 0.5
                
                null height 30
                
                # Botón de aceptar: aplica el idioma elegido y guarda la preferencia.
                textbutton _("Aceptar"):
                    action [Language(idioma_temp), Return()]
                    text_font "DejaVuSans.ttf"
                    text_size 35
                    text_color "#ffffff"
                    text_hover_color "#00ff00"
                    xalign 0.5


## Pantall para mostrar los logos
screen logo_centrado(titulo, subtitulo=None, logo=None, time=None):
    zorder 100

    vbox:
        align (0.5, 0.5)
        spacing 20

        add Composite((100, 300),(0, 0), Solid("#3a6ea5"), (10, 40), Text("Ícono\nLogo", size=16)): # [X]
        # add logo: # TODO: remplazar Placeholder(la linea de arriba) por add logo
            xalign 0.5

        text titulo:
            font "DejaVuSans.ttf"
            size 45
            color "#ffffff"
            text_align 0.5
            xalign 0.5
        if subtitulo:
            text subtitulo:
                font "DejaVuSans.ttf"
                size 30
                color "#ffffff"
                text_align 0.5
                xalign 0.5
    if time:
        timer time action Return()


## Pantalla para mostrar disclaimers con botón de aceptar.
screen disclaimer_con_aceptar(texto):
    modal True
    add Solid("#000000")
    vbox:
        align (0.5, 0.5)
        spacing 30
        text texto font "DejaVuSans.ttf" size 28 color "#ffffff" text_align 0.5 xalign 0.5
        textbutton _("Aceptar") action Return()


screen skip_splash_button():
    # Asegura que el botón siempre esté por encima de las imágenes del splash
    zorder 175

    textbutton _("Saltar >>"):
        # Posición en la esquina superiror derecha
        align (1.0, 0.0)
        offset (-40, 40)

        # Fondo y padding para que parezca botón
        background "#444444"
        padding (24, 10)

        # Estilo del texto del botón
        text_size 28
        text_color "#cccccc"
        text_hover_color "#ffffff"
        text_outlines [(2, "#000000", 0, 0)]

        # Acción: oculta este botón y salta al final del splashscreen
        action [
            SetVariable("skip_splash", True),
            Hide("skip_splash_button"),
            Function(renpy.end_interaction, None),
        ]

# --- 4. LÓGICA PRINCIPAL (LABEL GLOBAL) ------------------------------------

label splashscreen:
    
    # scene black 
    
    $ renpy.dynamic("quick_menu", "_skipping", "_rollback", "_dismiss_pause")
    $ quick_menu = False
    $ _skipping = False
    $ _rollback = False
    $ if persistent.first_splash: _dismiss_pause = False

    # --- SECUENCIA CONDICIONAL ---
    if persistent.first_splash and not config.developer:
        call .idioma            # Solo 1 Vez
        call .accessibility     # Solo 1 Vez
    call .age_verification      # una vez vrificada no vuelve, 
    # call .updater               # Nunca la primera vez
    call .credits               # la primera vez no se puede pasar por clicks 
    call .disclaimers           # Solo 1 vez se da acepta. y luego usa tiempo
    call .title                 # Solo la primera vez
    call .end_splashscreen

    # El return en el splashscreen siempre envía al main_menu
    return

# --- 4.1. Label local: Selección de idioma (first run) ---
label .idioma:
    call screen selector_idioma

    return

# --- 4.2. Label local: Configuración de accesibilidad (first run) ---
label .accessibility:
    call screen confirm(_("¿Deseas configura las opciones de accesibilidad?"), [Preference("accessibility menu"), Return(True)], Return(False) )
    # Si el jugador acepta, se abre el menú de preferencias (accesibilidad).
    
    return

# --- 4.4. Label local: Verificación de edad y DLC ---
label .age_verification:
    # -------------------------------------------------------------------------
    # ESCENARIO 1: El juego es completamente para adultos y NO tiene DLC.
    # Si el DLC no está instalado, pero el juego base ya es adulto,
    # la verificación debe ejecutarse siempre (primera vez), y si no se
    # puede determinar la edad, se pregunta. Si el jugador dice No, se cierra.
    # -------------------------------------------------------------------------
    if not persistent.adult_dlc_installed or persistent.age_verified:
        return

    # Obtener rango de edad de la plataforma.
    $ age_lower, age_upper = renpy.get_user_age()

    if age_upper < 18:
        # Menor de edad confirmado: denegar acceso al DLC.
        if EROGE:
            call screen popup_dialog(_("Acceso denegado."), _("Debes ser mayor de 18 años para acceder a este contenido.\nEl juego se cerrará."), ok_text=_("Aceptar"), ok_action=[Return(True), Quit(confirm=False)])
        elif persistent.first_splash:
            call screen popup_dialog(_("Acceso parcial."), _("Debes ser mayor de 18 años para acceder a este contenido.\nDLC adulto deshabilitado."), ok_text=_("Aceptar"), ok_action=Return(True))
        else: 
            call screen popup_dialog(_("Acceso parcial."), _("Contenido adulto deshabilitado."), time=2)

        $ persistent.adult_dlc_installed = False
        # TODO: verla forma de modificar el rated a "all [adult restinged]"
        # No se marca persistent.age_verified, pero se permite continuar con el juego base.
    elif age_lower >= 18:
        # Mayor de edad confirmado: permitir acceso.
        $ persistent.adult_dlc_installed = True # Restaura el dlc si se alcanza la mayoria de edad.
        $ persistent.age_verified = True
    else:
        # Rango desconocido (ej. escritorio, (-1, 150)): no se puede verificar.
        call screen popup_dialog(_("Verificación de edad no disponible."), _("No se pudo verificar tu edad.\n¿Eres mayor de edad."), ok_text=_("Sí"), ok_action=Return(True), cancel_text=_("No"), cancel_action=Return(False))

        if not _return and EROGE:
            call screen popup_dialog(_("Acceso denegado."), _("Debes ser mayor de 18 años para acceder a este contenido, El juego se cerrará."), ok_text=_("Aceptar"), ok_action=[Return(True), Quit(confirm=False)])
        elif not _return and persistent.first_splash:
            call screen popup_dialog(_("Acceso parcial."), _("Debes ser mayor de 18 años para acceder a este contenido, DLC adulto deshabilitado."), ok_text=_("Aceptar"), ok_action=Return(True))
            $ persistent.adult_dlc_installed = False
            # TODO: modificar el rated a "all [adult restinged]"
            # No se marca persistent.age_verified, pero se permite continuar con el juego base.
        elif not _return: 
            call screen popup_dialog(_("Acceso parcial."), _("Contenido adulto deshabilitado."), time=3)
        else:
            $ persistent.adult_dlc_installed = True
            $ persistent.age_verified = True
            
    return

# --- 4.5. Label local: Actualización ---   
label .updater:
    # TODO: 1.Arreglar
    #       2. ocurre una vez al mes, semana o nunca [añadir preference?]

    if persistent.first_splash:
        return

    # Mostramos aviso temporal mientras Ren'Py consulta el servidor (0.1s para que dibuje la pantalla antes de congelar la red)
    call screen confirm(_("Conectando"), message=_("Buscando actualizaciones disponibles..."), time=1.8, ok_action=Return(False))

    # Comprobamos si hay actualización (devuelve True o False)
    $ hay_actualizacion = updater.can_update(UPDATE_URL)

    # Si hay actualización, preguntamos al jugador
    if hay_actualizacion:
        call screen popup_dialog(title=_("¡Actualización disponible!"), message=_("Se ha encontrado una nueva versión del juego. ¿Deseas descargarla e instalarla ahora?"), ok_text=_("Actualizar ahora"), ok_action=Return(True), cancel_text=_("Más tarde"), cancel_action=Return(False))

        # Si el jugador pulsó "Actualizar ahora" (_return es True)
        if _return:
            $ updater.update(UPDATE_URL, restart=True)

    return

# --- 4.6. Label local: Créditos y disclaimers esenciales ---
label .credits:
    # TODO: despues de first run una pantalla por los 3

    if not persistent.first_splash:
        show screen skip_splash_button

    if persistent.first_splash:
        # Creditos de Developer # TODO: modificar
        call screen logo_centrado(_("Hecho por [build.developer]"), time=1.8)
        call screen logo_centrado(_("Hecho con Ren'Py."), time=1.8)
        call screen logo_centrado(_("Publicado por [build.publisher]"), time=1.8)
    else: # TODO: modificar a uno de 3 juntos
        show screen logo_centrado(_("los 3 EN 1"), time=2.8)
        pause 2.8
        hide screen logo_centrado

    return

# El tiempo estándar para un splash screen de créditos en videojuegos es de entre 2 y 3 segundos por pantalla.
# Para evitar que los jugadores se frustren antes de llegar al menú principal, toma en cuenta estas prácticas:
# • Duración total: Si tienes varias pantallas (motor gráfico, publisher y desarrollador), procura que el total acumulado no supere los 6 a 8 segundos.
# • Omisión (Skip): Permite saltar las pantallas presionando cualquier botón o tecla, especialmente después de que el jugador haya iniciado el juego por primera vez.
# • Agrupación: Si tienes varios logos secundarios (como middleware o herramientas), agrúpalos en una sola imagen para reducir el número de pantallas.
# • Carga en segundo plano: Aprovecha este tiempo para cargar los recursos del menú principal y disimular la espera.

# --- 4.7. Label local: Discliamers () ---

label .disclaimers:
    if skip_splash:
        return

    if persistent.first_splash:
        # (Con tiempo -> Oculta botones automáticamente y cierra solo)
        # un solo disclaimer acortado e invitando a visitar el "acerca de"(about) 
        call screen popup_dialog(title="ADVERTENCIA DE CONTENIDO", message=FICTION_TEXT, ok_text="OK", ok_action=Return(True))
        call screen popup_dialog(title="ADVERTENCIA DE CONTENIDO", message=CONTENT_TEXT, ok_text="OK", ok_action=Return(True))
        call screen popup_dialog(title="ADVERTENCIA DE CONTENIDO", message=ADULT_CONTENT_TEXT, ok_text="OK", ok_action=Return(True))
    else:  # TODO: hacer screen disclaimer
        # (Sin tiempo -> Muestra botón(es))
        # Varios disclaimer en uno
        show screen popup_dialog(title="ADVERTENCIA DE CONTENIDO", message=DISCLAIMER_SUMMARY, time=3.8, ok_action=Return(True))
        pause 3.8
        hide screen popup_dialog

    return

# --- 4.8. Label local: Título del juego (opcional) ---
label .title: # Sección opcional; se puede desactivar comentando esta llamada o la línea.
    if skip_splash:
        return
    
    if persistent.first_splash:
        pass # TODO: cambiar pass por un video: hacer show y hide. o ira a lavel y regresar.
            #        tenerlo en una label para poder usarlo en modo replay y galeria
    else:
        show screen logo_centrado(config.name, build.GAME_SUBTITLE, time=1.8)
        pause 1.8
        hide screen logo_centrado
        #with dissolve
        return

# --- 4.6. Label local: Punto --- #
label .end_splashscreen:
    ## aqui van las Magias finales, pero no incluir MUCHO retardo que hya terminar la splashSCREEN

    # Nos aseguramos de ocultar el botón si terminó por tiempo normal
    hide screen logo_centrado
    hide screen popup_dialog
    hide screen skip_splash_button

    $ persistent.first_splash = False
    
    return


# --- 5. FUNCIÓN AUXILIAR: ESCANEO DE IDIOMAS --------------------------------
# Inspirada en launcher/game/preferences.rpy.
# Devuelve una lista de tuplas (id_idioma, nombre_visible).

## @Config: Nombre visible del idioma de origen del juego.
## IMPORTANTE: None en Ren'Py NO es "English" — es el idioma en el que
## están escritos los .rpy del proyecto. Cambia esta cadena al nombre
## de ese idioma. Ejemplos: "English", "Español", "日本語", "Português (BR)".
define IDIOMA_ORIGEN_NOMBRE = "Español"


init python:
    def scan_translations():
        """
        Devuelve una lista de tuplas (id_idioma, nombre_visible).

        El primer elemento es siempre el idioma de origen (id=None), cuyo
        nombre visible se toma de IDIOMA_ORIGEN_NOMBRE. Los idiomas de
        tl/<idioma>/ se obtienen con la cadena de traducción estándar
        "{#language name and font}", que el desarrollador debe definir en
        cada archivo tl/<idioma>/ para que se muestre correctamente.

        Garantía: la lista nunca está vacía (siempre incluye el origen).
        """
        languages = list(renpy.known_languages())

        # Crear lista (id, nombre traducido) de los idiomas de tl/.
        rv = [
            (i, renpy.translate_string("{#language name and font}", i))
            for i in languages
        ]

        # Ordenar alfabéticamente por nombre visible.
        rv.sort(key=lambda a: renpy.filter_text_tags(a[1], allow=[]).lower())

        # Insertar el idioma de origen (None) al principio.
        # OJO: None representa el idioma del guion, no "English".
        rv.insert(0, (None, IDIOMA_ORIGEN_NOMBRE))

        return rv




    ### TODO PLANEADO. sacado de otro lado asi que hay que adecuar

    ## mini opening  ..........................................................
    ## [Se muestra siempre]
    ## [ si es video y no se ha visto al menos usa sola vez no se puede cortar]

    ## [Si es código el avance de dialgos será automatico, sin interaccion del click]
    ## para el avance automatico tambien se puede usar -> {w=1.0} y {nw}.
    ## otra opción es usar preferences.afm_enable = True y preferences.afm_enable = False

    ## agrega tu VIDEO aqui

    ## inicia avance automatico, dar clicks no lo interrumpe
    # python:
    #     preferences.afm_after_click = True
    #     preferences.afm_enable = True
    #     old_afm_time = preferences.afm_time
    #     preferences.afm_time = 30

    ### TODO agregar linea para inicair la replay

    ## agrega tu CODIGO aquí
    # scene bg black

    # if gui.language == "japanese-normal": # TODO buscar otra condición
    #     vcentered_n "日本語" # {w=0.5} {nw}

    #     vcentered_n "日本語2"
    # else:
    #     centered_n "Japonés"

    #     centered_n "Japonés2"

    ### TODO agregar linea para terminar la replay

    ## permitiravance por clicks
    # python:
    #     preferences.afm_after_click = False
    #     preferences.afm_enable = False
    #     preferences.afm_time = old_afm_time
    #     del old_afm_time

    ## mini prologo .............................................................
    ## [Una sola vez]

    ## TODO: agregar mini prologo[-],

    # if not persistent.splash:
    #     scene bg white
    #     e "gracias por descargar este juego. {p=0.5} {nw}"

    #     ### TODO agregar linea para replay

    #     e "1... {p=0.5}2 {nw}"

    #     e "2... {p=0.5}3 {nw}"

    #     ###  TODO agregar linea para terminar la replay

    #     $ persistent.splash = True


    ## Código ---------------------------------------------------------------------
    ## puedes ejecutar otras cosas. como progreso en tiempo real sin estar activo
    ## el juego

    # CODE

