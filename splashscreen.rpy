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


                        # $ renpy.block_rollback()

                        # $ _old_game_menu_screen = _game_menu_screen
                        # $ _game_menu_screen = None
                        # $ _old_history = _history
                        # $ _history = False

                        # python:
                        # if config.splashscreen_suppress_overlay:
                        #     renpy.dynamic(suppress_overlay=True, _confirm_quit=False)
                        # renpy.dynamic(_autosave=False)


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



                            # $ _game_menu_screen = _old_game_menu_screen
                            # $ del _old_game_menu_screen
                            # $ _history = _old_history
                            # $ del _old_history

                            # $ renpy.block_rollback()



    # return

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
# SISTEMA DE SPLASHSCREEN Y FIRST RUN (MONOLÍTICO)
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
define TEXTO_FICCION = _("Esta es una obra de ficción. Personajes, lugares y acontecimientos son ficticios. Cualquier semejanza con la realidad es coincidencia.")
define TEXTO_COPYRIGHT = _("© 20xx estudio_test. Todos los derechos reservados.")
define TEXTO_CONTENIDO_ADULTO = _("Este juego contiene contenido sexual explícito. Solo para mayores de 18 años. Todos los personajes son adultos.")
define TEXTO_AVISO_ADULTO = _("Si no eres mayor de edad, no debes acceder a este contenido.")

## @Config: Créditos del motor y publisher (placeholder).
define CREDITOS_RENPY = _("Hecho con Ren'Py. Ren'Py es software libre bajo licencia MIT. Visita renpy.org para más información.")
define CREDITOS_PUBLISHER = _("publisher_name - año")

## @Config: Título del juego (sección opcional).
define TITULO_JUEGO = "Nombre del Juego"
define SUBTITULO_JUEGO = "Subtítulo opcional"

# --- 2. PERSISTENCIA INDEPENDIENTE (FIRST RUN) -----------------------------

default persistent.splash_idioma_ok = False      # Selección de idioma completada
default persistent.splash_accesibilidad_ok = False # Configuración de accesibilidad vista
default persistent.splash_disclaimers_ok = False # Disclaimers aceptados
default persistent.splash_edad_ok = False        # Verificación de edad realizada
default persistent.splash_narrativa_ok = False   # Mini-prólogo completado

# --- 3. PANTALLAS REUTILIZABLES (SCREENS) ----------------------------------

## Pantalla base para mostrar texto centrado con fondo negro.
screen texto_centrado(titulo, subtitulo=None, tiempo=None):
    zorder 100
    add Solid("#000000")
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
screen selector_idioma():
    modal True
    add Solid("#000000")
    
    # Variable de pantalla: idioma seleccionado temporalmente.
    # Se inicializa con la preferencia actual del jugador.
    default idioma_temp = _preferences.language
    
    python:
        idiomas_disponibles = scan_translations()
        # Salvaguarda: si por cualquier motivo la lista llega vacía,
        # caemos a English (None = idioma por defecto de Ren'Py).
        if not idiomas_disponibles:
            idiomas_disponibles = [(None, "English")]
        solo_un_idioma = len(idiomas_disponibles) <= 1
    
    if solo_un_idioma:
        # No hay nada que elegir (solo inglés o lista vacía).
        # Aplicamos el idioma por defecto y salimos sin mostrar UI.
        timer 0.1 action [Language(None), SetVariable("persistent.splash_idioma_ok", True), Return()]
    else:
        vbox:
            align (0.5, 0.5)
            spacing 25
            
            text _("Selecciona tu idioma"):
                font "DejaVuSans.ttf"
                size 45
                color "#ffffff"
                xalign 0.5
            
            null height 20
            
            # Lista de idiomas: el seleccionado se resalta en amarillo.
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
                action [Language(idioma_temp), SetVariable("persistent.splash_idioma_ok", True), Return()]
                text_font "DejaVuSans.ttf"
                text_size 35
                text_color "#ffffff"
                text_hover_color "#00ff00"
                xalign 0.5

## Pantalla de confirmación de accesibilidad (sí/no).
screen pregunta_accesibilidad():
    modal True
    add Solid("#000000")
    vbox:
        align (0.5, 0.5)
        spacing 20
        text _("¿Deseas configurar las opciones de accesibilidad ahora?") font "DejaVuSans.ttf" size 30 color "#ffffff" text_align 0.5 xalign 0.5
        hbox:
            spacing 50
            textbutton _("Sí") action [ShowMenu("preferences"), SetVariable("persistent.splash_accesibilidad_ok", True), Return(True)]
            textbutton _("No") action [SetVariable("persistent.splash_accesibilidad_ok", True), Return(False)]

## Pantalla para mostrar disclaimers con botón de aceptar.
screen disclaimer_con_aceptar(texto):
    modal True
    add Solid("#000000")
    vbox:
        align (0.5, 0.5)
        spacing 30
        text texto font "DejaVuSans.ttf" size 28 color "#ffffff" text_align 0.5 xalign 0.5
        textbutton _("Aceptar") action [SetVariable("persistent.splash_disclaimers_ok", True), Return()]

# --- 4. LÓGICA PRINCIPAL (LABEL GLOBAL) ------------------------------------

label splashscreen:
    # --- SECUENCIA CONDICIONAL ---
    call .idioma
    call .accesibilidad
    call .creditos_y_disclaimers
    call .edad_y_dlc
    call .narrativa_bienvenida
    call .titulo_final

    return

# --- 4.1. Label local: Selección de idioma (first run) ---
label .idioma:
    if persistent.splash_idioma_ok:
        return

    call screen selector_idioma
    # La acción del botón ya guarda persistent.splash_idioma_ok y cambia el idioma.
    return

# --- 4.2. Label local: Configuración de accesibilidad (first run) ---
label .accesibilidad:
    if persistent.splash_accesibilidad_ok:
        return

    #[X] scene black
    call screen pregunta_accesibilidad
    # Si el jugador acepta, se abre el menú de preferencias (accesibilidad).
    # Ren'Py restaurará automáticamente la pantalla al volver.
    return

# --- 4.3. Label local: Créditos y disclaimers esenciales ---
label .creditos_y_disclaimers:
    # Créditos del motor (siempre se muestran, temporizados).
    #[X] scene black
    show screen texto_centrado(CREDITOS_RENPY, tiempo=3.0)
    pause 3.0
    hide screen texto_centrado

    # Disclaimers: primera vez requiere aceptación explícita.
    if not persistent.splash_disclaimers_ok:
        call screen disclaimer_con_aceptar(TEXTO_FICCION + "\n\n" + TEXTO_COPYRIGHT)
        if persistent.adult_dlc_installed:
            call screen disclaimer_con_aceptar(TEXTO_CONTENIDO_ADULTO + "\n\n" + TEXTO_AVISO_ADULTO)
    else:
        # Ejecuciones posteriores: solo aviso temporizado.
        show screen texto_centrado(TEXTO_FICCION, tiempo=5.0)
        pause 5.0
        hide screen texto_centrado
        if persistent.adult_dlc_installed:
            show screen texto_centrado(TEXTO_CONTENIDO_ADULTO, tiempo=5.0)
            pause 5
            hide screen texto_centrado
    return

# --- 4.4. Label local: Verificación de edad y DLC ---
label .edad_y_dlc:
    # Solo se ejecuta si el DLC está instalado y no se ha verificado antes.
    if not persistent.adult_dlc_installed or persistent.splash_edad_ok:
        return

    # Obtener rango de edad de la plataforma.
    $ age_lower, age_upper = renpy.get_user_age()

    if age_upper < 18:
        # Menor de edad confirmado: denegar acceso al DLC.
        #[X] scene black
        show screen texto_centrado(_("Acceso denegado."), _("Debes ser mayor de 18 años para acceder a este contenido."), tiempo=4.0)
        pause 4.0
        hide screen texto_centrado
        # No se marca splash_edad_ok, pero se permite continuar con el juego base.
    elif age_lower >= 18:
        # Mayor de edad confirmado: permitir acceso.
        $ persistent.splash_edad_ok = True
    else:
        # Rango desconocido (ej. escritorio, (-1, 150)): no se puede verificar.
        # Se muestra un aviso y se permite continuar, pero no se autoriza el DLC.
        #[X] scene black
        show screen texto_centrado(_("Verificación de edad no disponible."), _("No se pudo verificar tu edad. El contenido para adultos permanecerá bloqueado."), tiempo=4.0)
        pause 4.0
        hide screen texto_centrado
        # No se marca persistent.splash_edad_ok.
    return

# --- 4.5. Label local: Experiencia narrativa de bienvenida (first run) ---
label .narrativa_bienvenida:
    if persistent.splash_narrativa_ok:
        return

    # --- RESTRICCIONES TEMPORALES ---
    $ _history = False                # Desactivar historial
    $ renpy.block_rollback()          # Bloquear rollback
    $ _game_menu_screen = None        # Deshabilitar menú de juego (guardar/cargar)
    $ quick_menu = False              # Ocultar menú rápido

    # --- MINI-PRÓLOGO (contenido editable) ---
    #[X] scene black
    with dissolve
    "Bienvenido a nombre_del_juego."
    "Esta es una breve experiencia de introducción."
    "Disfruta de tu estancia."
    # Aquí se pueden añadir diálogos, imágenes, etc.

    # --- RESTAURAR PREFERENCIAS ---
    $ _history = True
    $ _game_menu_screen = "save"      # Restaurar valor por defecto (o el que uses)
    $ quick_menu = True
    # Nota: renpy.block_rollback() solo bloquea hasta ese punto; el rollback
    # vuelve a estar disponible para acciones posteriores.

    $ persistent.splash_narrativa_ok = True
    return

# --- 4.6. Label local: Título del juego (opcional) ---
label .titulo_final:
    # Sección opcional; se puede desactivar comentando esta llamada o la línea.
    #[X] scene black
    show screen texto_centrado(TITULO_JUEGO, SUBTITULO_JUEGO, tiempo=3.0)
    pause 3.0
    hide screen texto_centrado
    with dissolve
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

        # Eliminar 'piglatin' (usado solo para pruebas).
        if "piglatin" in languages:
            languages.remove("piglatin")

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