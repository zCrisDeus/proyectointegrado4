/* ==========================================================
   DSM Portal – JavaScript Principal
   ========================================================== */

// Al recargar cualquier página (F5 / Ctrl+Shift+R / botón recargar), volver arriba.
(function () {
    var navEntries = performance.getEntriesByType && performance.getEntriesByType('navigation');
    var navType = navEntries && navEntries.length ? navEntries[0].type : '';
    var isReload = navType === 'reload' || (performance.navigation && performance.navigation.type === 1);
    if (isReload) {
        if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
        window.scrollTo(0, 0);
        window.addEventListener('load', function () { window.scrollTo(0, 0); }, { once: true });
    }
})();

document.addEventListener('DOMContentLoaded', function () {

    // ---- Font Size Controls ----
    const root = document.documentElement;
    const baseFontSize = 16;
    let currentSize = parseFloat(localStorage.getItem('dsm-font-size')) || baseFontSize;
    root.style.setProperty('--dsm-font-size-base', currentSize + 'px');
    root.style.fontSize = currentSize + 'px';

    document.querySelectorAll('[data-font-action]').forEach(btn => {
        btn.addEventListener('click', function () {
            const action = this.getAttribute('data-font-action');
            if (action === 'decrease' && currentSize > 12) currentSize -= 2;
            else if (action === 'increase' && currentSize < 24) currentSize += 2;
            else if (action === 'reset') currentSize = baseFontSize;
            root.style.setProperty('--dsm-font-size-base', currentSize + 'px');
            root.style.fontSize = currentSize + 'px';
            localStorage.setItem('dsm-font-size', currentSize);
        });
    });

    // ---- High Contrast Mode ----
    const contrastBtn = document.getElementById('btn-contrast');
    if (contrastBtn) {
        // Restore saved state
        if (localStorage.getItem('dsm-high-contrast') === 'true') {
            document.body.classList.add('high-contrast');
            contrastBtn.classList.add('active');
        }
        contrastBtn.addEventListener('click', function () {
            document.body.classList.toggle('high-contrast');
            const isActive = document.body.classList.contains('high-contrast');
            this.classList.toggle('active', isActive);
            localStorage.setItem('dsm-high-contrast', isActive);
        });
    }

    /* ---- Selector de idioma (Español / Mapudungun) ----
       Traduce la INTERFAZ del portal: menú, banner, títulos, botones,
       etiquetas y mensajes. El contenido institucional (nombres de
       programas, noticias, comunas y textos legales) se mantiene en
       español, porque son datos oficiales y no se traducen. */
    const translations = {
        'es': {
            // Navegación
            'skip-link': 'Saltar al contenido principal',
            'demo-strip': 'Portal en demostración: los datos de solicitudes y encuestas son ficticios.',
            'nav-inicio': 'Inicio',
            'nav-establecimientos': 'Establecimientos',
            'nav-programas': 'Programas',
            'nav-tramites': 'Trámites y OIRS',
            'nav-noticias': 'Noticias',
            'nav-contacto': 'Contacto',
            'nav-users': 'Usuarios',
            'nav-dashboard': 'Dashboard',
            'nav-logout': 'Salir',
            'nav-logout-title': 'Cerrar sesión',
            'nav-login': 'Acceso Funcionarios',
            'brand-sub': 'Departamento de Salud Municipal',
            // Hero
            'hero-label': 'DEPARTAMENTO DE SALUD MUNICIPAL · PADRE LAS CASAS',
            'hero-title-1': 'Salud primaria',
            'hero-title-2': 'cercana, digna y conectada',
            'hero-title-3': 'con tu comunidad',
            'btn-oirs': 'Ingresar Solicitud OIRS',
            'btn-encuesta': 'Evaluar Atención',
            'btn-folio': 'Consultar Folio',
            'indicator-1': '15 días hábiles garantizados',
            'indicator-2': '100% anónimo en satisfacción',
            'indicator-3': '6 establecimientos en red',
            'quick-title-1': 'Pedir Hora (Telesalud)',
            'quick-desc-1': 'Solicite hora médica a través del sistema de atención telefónica y remota.',
            'quick-title-2': 'Horarios y Urgencia SAR',
            'quick-desc-2': 'Consulte horarios de atención y servicio de urgencia SAR 24/7.',
            'quick-title-3': 'OIRS y Satisfacción',
            'quick-desc-3': 'Ingrese solicitudes, reclamos, sugerencias o evalúe su atención.',
            'quick-title-4': 'Inscripción en CESFAM',
            'quick-desc-4': 'Requisitos y pasos para inscribirse en el CESFAM de su sector.',
            // Banner
            'banner-title': '¡Te damos la bienvenida a tu salud!',
            'banner-subtitle': 'Departamento de Salud Municipal · Padre Las Casas',
            'banner-chip': 'Atención 24/7',
            'banner-cta': 'Encuentra tu CESFAM',
            // Barra de accesibilidad
            'util-font-decrease': 'Reducir texto',
            'util-font-reset': 'Texto normal',
            'util-font-increase': 'Aumentar texto',
            'util-contrast': 'Alto Contraste',
            'util-lang-hint': 'Traduce la interfaz. El contenido institucional se mantiene en español.',
            'lang-group': 'Idioma del portal',
            'nav-toggle': 'Abrir menú de navegación',
            'back-to-top': 'Volver arriba',
            // Pie de página
            'footer-about': 'Sobre el DSM',
            'footer-about-text': 'El Departamento de Salud Municipal de Padre Las Casas administra la red de atención primaria de salud de la comuna, compuesta por CESFAM, CECOSF, Postas Rurales y el servicio de urgencia SAR 24/7.',
            'footer-links': 'Enlaces Rápidos',
            'footer-contact': 'Contacto',
            'footer-link-oirs': 'Solicitud OIRS',
            'footer-link-survey': 'Encuesta de Satisfacción',
            'footer-link-folio': 'Consultar Folio',
            'footer-link-hours': 'Horarios y Urgencia SAR',
            'footer-link-inscripcion': 'Inscripción CESFAM',
            'footer-hours': 'Lunes a Viernes 08:00 – 17:00',
            'footer-copyright': '© 2026 Departamento de Salud Municipal – Ilustre Municipalidad de Padre Las Casas. Todos los derechos reservados.',
            // Inicio
            'home-hero-p1': 'Encuentra tu CESFAM más cercano, accede al servicio de urgencia SAR 24/7, ingresa requerimientos OIRS con plazo legal de',
            'home-hero-p2': '15 días hábiles',
            'home-hero-p3': 'y evalúa la calidad de atención mediante nuestra encuesta anónima de satisfacción.',
            'home-card-title': 'Red de Salud Primaria',
            'home-card-text': 'Equipo comprometido con la salud de más de 80.000 vecinos de Padre Las Casas',
            'home-card-badge': 'Red APS Acreditada',
            'home-quick-title': 'Accesos Rápidos',
            'home-quick-sub': 'Servicios y trámites disponibles para vecinos y vecinas de Padre Las Casas',
            'home-programs-title': 'Programas de Salud',
            'home-programs-sub': 'Nuestros programas de atención integral para toda la comunidad',
            'home-news-title': 'Noticias',
            'home-news-sub': 'Mantente informado/a sobre las novedades del DSM',
            'home-news-all': 'Ver todas las noticias',
            'home-modal-title': 'Pedir Hora – Telesalud',
            'home-modal-intro': 'Para solicitar hora médica puede utilizar los siguientes canales:',
            'home-modal-ch1': 'Call Center Telesalud',
            'home-modal-ch1-a': 'Llame al',
            'home-modal-ch2': 'Presencialmente en SOME',
            'home-modal-ch2-desc': 'Acérquese al SOME de su CESFAM con su cédula de identidad',
            'home-modal-ch3': 'Horario de Agendamiento',
            'home-modal-hours': 'Lunes a Viernes: 08:00 – 16:30 hrs',
            'home-modal-option': 'opción 1',
            'home-modal-note': 'Recuerde tener a mano su',
            'home-modal-note-b': 'Cédula de Identidad',
            'home-modal-note-c': 'y estar inscrito en un CESFAM de la red.',
            // Páginas de contenido
            'prog-title': 'Programas de Salud',
            'prog-sub': 'Programas de atención integral del Departamento de Salud Municipal',
            'prog-empty': 'No hay programas registrados.',
            'news-title': 'Noticias',
            'news-sub': 'Novedades y comunicados del Departamento de Salud Municipal',
            'news-featured': 'Destacada',
            'news-empty': 'No hay noticias publicadas.',
            'news-back': 'Volver a Noticias',
            'estab-title': 'Establecimientos de Salud',
            'estab-sub': 'Red de atención primaria de salud de la comuna de Padre Las Casas',
            'estab-empty': 'No hay establecimientos registrados.',
            'contact-title': 'Contacto',
            'contact-sub': 'Canales de comunicación del Departamento de Salud Municipal',
            'contact-dir': 'Dirección DSM',
            'contact-address': 'Dirección',
            'contact-phone': 'Teléfono Central',
            'contact-email': 'Correo Electrónico',
            'contact-hours': 'Horario de Atención',
            'contact-schedule': 'Lunes a Viernes: 08:00 – 17:00 hrs',
            'contact-sar-hours': 'Urgencia SAR: 24 horas, 7 días',
            'contact-alert': 'Para consultas de salud general, llame a',
            'contact-estabs': 'Establecimientos',
            // OIRS
            'oirs-title': 'Ingresar Solicitud OIRS',
            'oirs-sub': 'Oficina de Informaciones, Reclamos y Sugerencias.',
            'oirs-deadline': 'Plazo legal de respuesta:',
            'oirs-deadline-b': '15 días hábiles',
            'oirs-label-tipo': 'Tipo de solicitud',
            'oirs-label-nombre': 'Nombre completo',
            'oirs-label-rut': 'RUT (opcional)',
            'oirs-label-email': 'Correo electrónico',
            'oirs-label-telefono': 'Teléfono',
            'oirs-label-establecimiento': 'Establecimiento',
            'oirs-label-asunto': 'Asunto',
            'oirs-label-descripcion': 'Descripción',
            'oirs-submit': 'Enviar Solicitud',
            'oirs-privacy': 'Sus datos son tratados conforme a la Ley 19.628 de Protección de Datos Personales.',
            // Consulta de folio
            'folio-title': 'Consultar Estado de Solicitud',
            'folio-sub': 'Ingrese su número de folio OIRS para verificar el estado.',
            'folio-label': 'Número de folio',
            'folio-submit': 'Buscar Solicitud',
            'folio-heading': 'Solicitud',
            'folio-tipo': 'Tipo',
            'folio-estado': 'Estado',
            'folio-fecha': 'Fecha de ingreso',
            'folio-establecimiento': 'Establecimiento',
            'folio-asunto': 'Asunto',
            'folio-respuesta': 'Respuesta:',
            'folio-answered': 'Respondido el',
            'folio-by': 'por',
            'folio-plazo': 'Plazo legal de respuesta (15 días hábiles)',
            'folio-no-deadline': 'Sin plazo definido',
            'folio-overdue': 'Plazo vencido',
            'folio-no-estab': 'No especificado',
            'status-recibida': 'Recibida',
            'status-en-proceso': 'En proceso',
            'status-resuelta': 'Resuelta',
            'status-cerrada': 'Cerrada',
            // Encuesta
            'survey-title': 'Encuesta de Satisfacción',
            'survey-sub': 'Evalúe la calidad de la atención recibida.',
            'survey-anon': 'Esta encuesta es 100% anónima.',
            'survey-section': 'Datos demográficos (opcional)',
            'survey-submit': 'Enviar Evaluación',
            'survey-privacy': 'Encuesta 100% anónima. Los datos se usan únicamente para mejorar la calidad de atención.',
            'survey-label-estab': 'Establecimiento',
            'survey-label-trato': 'Trato personal',
            'survey-label-espera': 'Tiempo de espera',
            'survey-label-info': 'Información recibida',
            'survey-label-infra': 'Infraestructura',
            'survey-label-satisf': 'Satisfacción general',
            'survey-label-edad': 'Rango de edad',
            'survey-label-genero': 'Género',
            'survey-label-pueblo': 'Pertenezco a un pueblo originario',
            'survey-label-comentario': 'Comentario',
            // Acceso funcionarios
            'login-title': 'Acceso Funcionarios',
            'login-sub': 'Departamento de Salud Municipal – Padre Las Casas',
            'login-user': 'Usuario',
            'login-pass': 'Contraseña',
            'login-error': 'Usuario o contraseña incorrectos. Intente nuevamente.',
            'login-submit': 'Iniciar Sesión',
            'login-restricted': 'Acceso restringido a personal autorizado del DSM.',
            'login-demo': 'Credenciales de prueba (haz clic para rellenar)',
            // Comprobantes
            'exit-oirs-title': 'Solicitud Registrada Exitosamente',
            'exit-oirs-sub': 'Su solicitud OIRS ha sido ingresada al sistema.',
            'exit-oirs-save': 'Guarde este número de folio para consultar el estado de su solicitud.',
            'exit-info': 'Información importante:',
            'exit-tipo': 'Tipo:',
            'exit-estado': 'Estado actual:',
            'exit-plazo': 'Plazo de respuesta:',
            'exit-consult': 'Puede consultar el estado en cualquier momento con su número de folio.',
            'exit-survey-title': '¡Gracias por su evaluación!',
            'exit-survey-sub': 'Su opinión nos ayuda a mejorar la calidad de atención.',
            'exit-summary': 'Resumen de su evaluación:',
            'exit-trato': 'Trato del personal:',
            'exit-espera': 'Tiempo de espera:',
            'exit-info2': 'Información:',
            'exit-infra': 'Infraestructura:',
            'exit-satisf': 'Satisfacción general:',
            'hours-title': 'Horarios y Urgencia SAR',
            'hours-sub': 'Horarios de atención y servicio de urgencia SAR de la red de salud primaria',
            'hours-sar-title': 'Servicio de Atención Primaria de Urgencia (SAR) – 24/7',
            'hours-sar-text': 'Atención de urgencia las 24 horas, los 7 días de la semana.',
            'hours-table-title': 'Horarios por Establecimiento',
            'hours-col-estab': 'Establecimiento',
            'hours-col-tipo': 'Tipo',
            'hours-col-week': 'Lunes a Viernes',
            'hours-col-sat': 'Sábado',
            'hours-col-sar': 'Urgencia SAR',
            'hours-closed': 'Cerrado',
            'hours-samu-desc': 'Emergencias médicas graves que requieren ambulancia.',
            'hours-responde-desc': 'Orientación médica telefónica 24/7.',
            'hours-sar-desc': 'Urgencia primaria 24 horas.',
            'insc-title': 'Inscripción en CESFAM',
            'insc-sub': 'Requisitos y pasos para inscribirse en un Centro de Salud Familiar',
            'insc-req-title': 'Requisitos',
            'insc-steps-title': 'Pasos a seguir',
            'insc-step1': 'Reúna los documentos',
            'insc-step1-desc': 'Prepare su cédula, comprobante de domicilio y credencial FONASA.',
            'insc-step2': 'Acérquese al CESFAM',
            'insc-step2-desc': 'Visite el CESFAM más cercano a su domicilio en horario de atención.',
            'insc-step3': 'Diríjase al SOME',
            'insc-step3-desc': 'En la Oficina SOME realizarán su inscripción y la de su grupo familiar.',
            'insc-step4': 'Reciba su carnet',
            'insc-step4-desc': 'Le entregarán el carnet de inscripción con su sector asignado.',
            'insc-alert': 'La inscripción es gratuita y le permite acceder a todas las prestaciones de salud primaria de la red DSM Padre Las Casas.',
            'insc-available': 'CESFAM disponibles',
            'back-home': 'Volver al Inicio',
        },
        'map': {
            // Navegación
            'skip-link': 'Amuge wüne zugu mew',
            'demo-strip': 'Tüfachi portal küme pen: OIRS ka chalintukun zugu mupiltun.',
            'nav-inicio': 'Wüne',
            'nav-establecimientos': 'Lawen ruka',
            'nav-programas': 'Küzaw',
            'nav-tramites': 'Nütramkan ka OIRS',
            'nav-noticias': 'Werküñ',
            'nav-contacto': 'Nütramyefel',
            'nav-users': 'Küzawfe',
            'nav-dashboard': 'Küzaw pelon',
            'nav-logout': 'Tripay',
            'nav-logout-title': 'Tripay',
            'nav-login': 'Küzawfe konün',
            'brand-sub': 'Lawen Küzaw Warria',
            // Hero
            'hero-label': 'LAWEN KÜZAW WARRIA MEW · PADRE LAS CASAS',
            'hero-title-1': 'Lawen küzaw',
            'hero-title-2': 'wüfko, nor ka müley',
            'hero-title-3': 'mi lof mew',
            'btn-oirs': 'OIRS Nütramkan Konün',
            'btn-encuesta': 'Chalintukun Lawen',
            'btn-folio': 'Folio Kintuael',
            'indicator-1': '15 antü zew küme zugu',
            'indicator-2': '100% kimünnon am chalintukun',
            'indicator-3': '6 lawen ruka',
            'quick-title-1': 'Ora Nüküfün (Telesalud)',
            'quick-desc-1': 'Nüküfüge ora teléfono ka internet mew.',
            'quick-title-2': 'Ora ka Urgencia SAR',
            'quick-desc-2': 'Kimafige ora atención ka SAR 24/7.',
            'quick-title-3': 'OIRS ka Chalintukun',
            'quick-desc-3': 'Nütramkan, sugerencia ka chalintukun mi lawen.',
            'quick-title-4': 'CESFAM mew Konün',
            'quick-desc-4': 'Chem müley ka chumafuymi CESFAM mew konael.',
            // Banner
            'banner-title': 'Mari mari, küme lawen!',
            'banner-subtitle': 'Lawen Küzaw · Padre Las Casas',
            'banner-chip': 'Küzaw 24/7',
            'banner-cta': 'Kintufige mi CESFAM',
            // Barra de accesibilidad
            'util-font-decrease': 'Pichi wirin',
            'util-font-reset': 'Kiñe wirin',
            'util-font-increase': 'Müna wirin',
            'util-contrast': 'Küme ad',
            'util-lang-hint': 'Küme nütramkay. Lawen zugu español mew müley.',
            'lang-group': 'Nütramkan zugu',
            'nav-toggle': 'Wülün menú',
            'back-to-top': 'Püramün',
            // Pie de página
            'footer-about': 'DSM Küzaw',
            'footer-about-text': 'Padre Las Casas Lawen Küzaw nielu kom lawen ruka: CESFAM, CECOSF, Posta Rural ka SAR 24/7.',
            'footer-links': 'Wüfko Link',
            'footer-contact': 'Nütramyefel',
            'footer-link-oirs': 'OIRS Nütramkan',
            'footer-link-survey': 'Chalintukun',
            'footer-link-folio': 'Folio Kintuael',
            'footer-link-hours': 'Ora ka Urgencia SAR',
            'footer-link-inscripcion': 'CESFAM Konün',
            'footer-hours': 'Lunes a Viernes 08:00 – 17:00',
            'footer-copyright': '© 2026 Lawen Küzaw – Padre Las Casas warria. Kom zugu nielu.',
            // Inicio
            'home-hero-p1': 'Kintufige mi CESFAM, konfinge SAR 24/7 mew, wülün OIRS nütramkan antü',
            'home-hero-p2': '15 antü',
            'home-hero-p3': 'ka chalintukunge lawen küme küzaw.',
            'home-card-title': 'Lawen Ruka',
            'home-card-text': 'Küzawfe küme piwke mew 80.000 che Padre Las Casas',
            'home-card-badge': 'APS Küme Kimnielu',
            'home-quick-title': 'Müwün Konün',
            'home-quick-sub': 'Küzaw ka trámite kom che Padre Las Casas mew',
            'home-programs-title': 'Lawen Küzaw',
            'home-programs-sub': 'Lawen küzaw kom lof mew',
            'home-news-title': 'Werküñ',
            'home-news-sub': 'Kimnge DSM werküñ mew',
            'home-news-all': 'Kom werküñ pen',
            'home-modal-title': 'Ora Nüküfün – Telesalud',
            'home-modal-intro': 'Ora nüküfün mew, tüfachi küzaw:',
            'home-modal-ch1': 'Call Center Telesalud',
            'home-modal-ch1-a': 'Ngütränge',
            'home-modal-ch2': 'SOME mew',
            'home-modal-ch2-desc': 'Amuge SOME mew, mi cédula ka',
            'home-modal-ch3': 'Ora Nüküfün',
            'home-modal-hours': 'Lunes a Viernes: 08:00 – 16:30 hrs',
            'home-modal-option': 'opción 1',
            'home-modal-note': 'Püne mi',
            'home-modal-note-b': 'Cédula',
            'home-modal-note-c': 'ka CESFAM mew konkeymi.',
            // Páginas de contenido
            'prog-title': 'Lawen Küzaw',
            'prog-sub': 'Lawen küzaw kom lof mew',
            'prog-empty': 'Ngünechen küzaw ngelai.',
            'news-title': 'Werküñ',
            'news-sub': 'DSM werküñ',
            'news-featured': 'Püramkelu',
            'news-empty': 'Ngünechen werküñ ngelai.',
            'news-back': 'Werküñ mew tripay',
            'estab-title': 'Lawen Ruka',
            'estab-sub': 'Padre Las Casas lawen ruka',
            'estab-empty': 'Ngünechen lawen ruka ngelai.',
            'contact-title': 'Nütramyefel',
            'contact-sub': 'DSM nütramkan',
            'contact-dir': 'DSM Ruka',
            'contact-address': 'Chew müley',
            'contact-phone': 'Teléfono',
            'contact-email': 'E-mail',
            'contact-hours': 'Ora küzaw',
            'contact-schedule': 'Lunes a Viernes: 08:00 – 17:00 hrs',
            'contact-sar-hours': 'Urgencia SAR: 24 hora, 7 antü',
            'contact-alert': 'Lawen nütramkan mew, ngütränge',
            'contact-estabs': 'Lawen ruka',
            // OIRS
            'oirs-title': 'OIRS Nütramkan Konün',
            'oirs-sub': 'Nütramkan, küpa kimün ka küpa wülün.',
            'oirs-deadline': 'Antü llowdungu:',
            'oirs-deadline-b': '15 antü',
            'oirs-label-tipo': 'Nütramkan chumül',
            'oirs-label-nombre': 'Üy',
            'oirs-label-rut': 'RUT',
            'oirs-label-email': 'E-mail',
            'oirs-label-telefono': 'Teléfono',
            'oirs-label-establecimiento': 'Lawen ruka',
            'oirs-label-asunto': 'Zugu',
            'oirs-label-descripcion': 'Nütram',
            'oirs-submit': 'Nütramkan Wülün',
            'oirs-privacy': 'Mi kimün küme llowün Ley 19.628 mew.',
            // Consulta de folio
            'folio-title': 'Nütramkan Kintuael',
            'folio-sub': 'Kintufige mi folio OIRS.',
            'folio-label': 'Folio',
            'folio-submit': 'Nütramkan Kintun',
            'folio-heading': 'Nütramkan',
            'folio-tipo': 'Chumül',
            'folio-estado': 'Chumül müley',
            'folio-fecha': 'Antü konün',
            'folio-establecimiento': 'Lawen ruka',
            'folio-asunto': 'Zugu',
            'folio-respuesta': 'Llowdungu:',
            'folio-answered': 'Llowdungu antü',
            'folio-by': 'mew',
            'folio-plazo': 'Antü llowdungu (15 antü)',
            'folio-no-deadline': 'Antü ngelai',
            'folio-overdue': 'Antü rupay',
            'folio-no-estab': 'Kimnielay',
            'status-recibida': 'Llowün',
            'status-en-proceso': 'Küzaw mew',
            'status-resuelta': 'Küme',
            'status-cerrada': 'Nürüf',
            // Encuesta
            'survey-title': 'Chalintukun',
            'survey-sub': 'Chalintukunge lawen küme küzaw.',
            'survey-anon': 'Tüfachi chalintukun 100% kimngelay.',
            'survey-section': 'Che kimün (küpa)',
            'survey-submit': 'Chalintukun Wülün',
            'survey-privacy': '100% kimngelay. Tüfachi kimün küme küzaw mew.',
            'survey-label-estab': 'Lawen ruka',
            'survey-label-trato': 'Küme nütram',
            'survey-label-espera': 'Ürke antü',
            'survey-label-info': 'Kimün llowün',
            'survey-label-infra': 'Ruka',
            'survey-label-satisf': 'Küme piwke',
            'survey-label-edad': 'Niechi antü',
            'survey-label-genero': 'Genro',
            'survey-label-pueblo': 'Mapuche ñi tuwün',
            'survey-label-comentario': 'Ngülam',
            // Acceso funcionarios
            'login-title': 'Küzawfe Konün',
            'login-sub': 'Lawen Küzaw – Padre Las Casas',
            'login-user': 'Üy',
            'login-pass': 'Ngülam',
            'login-error': 'Üy ka ngülam kümelay. Kintunge.',
            'login-submit': 'Konün',
            'login-restricted': 'Küzawfe mew konün.',
            'login-demo': 'Kintuael küzawfe (clic mew)',
            // Comprobantes
            'exit-oirs-title': 'Nütramkan Konün Küme',
            'exit-oirs-sub': 'Mi OIRS nütramkan konürpu.',
            'exit-oirs-save': 'Püne tüfachi folio.',
            'exit-info': 'Kimelchi zugu:',
            'exit-tipo': 'Chumül:',
            'exit-estado': 'Chumül müley:',
            'exit-plazo': 'Antü llowdungu:',
            'exit-consult': 'Kimafimi mi folio mew.',
            'exit-survey-title': 'Chaltu mai, mi chalintukun!',
            'exit-survey-sub': 'Mi zugu küme küzaw mew.',
            'exit-summary': 'Mi chalintukun:',
            'exit-trato': 'Küme nütram:',
            'exit-espera': 'Ürke antü:',
            'exit-info2': 'Kimün:',
            'exit-infra': 'Ruka:',
            'exit-satisf': 'Küme piwke:',
            'hours-title': 'Ora ka Urgencia SAR',
            'hours-sub': 'Ora küzaw ka urgencia SAR lawen ruka mew',
            'hours-sar-title': 'Urgencia SAR – 24/7',
            'hours-sar-text': 'Urgencia küzaw 24 hora, 7 antü.',
            'hours-table-title': 'Ora lawen ruka mew',
            'hours-col-estab': 'Lawen ruka',
            'hours-col-tipo': 'Chumül',
            'hours-col-week': 'Lunes a Viernes',
            'hours-col-sat': 'Sábado',
            'hours-col-sar': 'Urgencia SAR',
            'hours-closed': 'Nürüf',
            'hours-samu-desc': 'Müna kutran, ambulancia.',
            'hours-responde-desc': 'Teléfono lawen nütramkan 24/7.',
            'hours-sar-desc': 'Urgencia 24 hora.',
            'insc-title': 'CESFAM Konün',
            'insc-sub': 'Chem müley ka chumafuymi CESFAM mew konael',
            'insc-req-title': 'Chem müley',
            'insc-steps-title': 'Chumafuymi',
            'insc-step1': 'Nüfinge dokumento',
            'insc-step1-desc': 'Püne cédula, ruka dokumento ka FONASA kard.',
            'insc-step2': 'Amuge CESFAM mew',
            'insc-step2-desc': 'Amuge CESFAM mi ruka mew, ora küzaw mew.',
            'insc-step3': 'Amuge SOME mew',
            'insc-step3-desc': 'SOME mew konün mi ka mi che ka.',
            'insc-step4': 'Llowfinge kard',
            'insc-step4-desc': 'Wülkeymi konün kard.',
            'insc-alert': 'Konün ngelay. Kom lawen küzaw DSM Padre Las Casas mew.',
            'insc-available': 'CESFAM müley',
            'back-home': 'Wüne',
        }
    };

    let currentLang = localStorage.getItem('dsm-lang') || 'es';

    // Cambia solo los nodos de texto, sin borrar los iconos del elemento.
    function setTextPreservingIcons(el, value) {
        if (!el) return;
        let replaced = false;
        el.childNodes.forEach(function (node) {
            if (node.nodeType === Node.TEXT_NODE && node.nodeValue.trim() !== '') {
                const before = node.nodeValue.match(/^\s*/)[0];
                const after = node.nodeValue.match(/\s*$/)[0];
                node.nodeValue = before + value + after;
                replaced = true;
            }
        });
        if (!replaced) {
            el.appendChild(document.createTextNode(value));
        }
    }

    function applyTranslations(lang) {
        const trans = translations[lang];
        if (!trans) return;

        document.querySelectorAll('[data-i18n]').forEach(function (el) {
            const value = trans[el.getAttribute('data-i18n')];
            if (value === undefined) return;
            setTextPreservingIcons(el, value);
        });

        document.querySelectorAll('[data-i18n-placeholder]').forEach(function (el) {
            const value = trans[el.getAttribute('data-i18n-placeholder')];
            if (value !== undefined) el.setAttribute('placeholder', value);
        });

        document.querySelectorAll('[data-i18n-title]').forEach(function (el) {
            const value = trans[el.getAttribute('data-i18n-title')];
            if (value !== undefined) el.setAttribute('title', value);
        });

        document.querySelectorAll('[data-i18n-aria]').forEach(function (el) {
            const value = trans[el.getAttribute('data-i18n-aria')];
            if (value !== undefined) el.setAttribute('aria-label', value);
        });

        document.documentElement.lang = (lang === 'map') ? 'arn' : 'es';

        document.querySelectorAll('[data-lang]').forEach(function (btn) {
            const active = btn.getAttribute('data-lang') === lang;
            btn.classList.toggle('active', active);
            btn.setAttribute('aria-pressed', active ? 'true' : 'false');
        });

        currentLang = lang;
        localStorage.setItem('dsm-lang', lang);
    }

    // Aplicar idioma guardado
    applyTranslations(currentLang);

    document.querySelectorAll('[data-lang]').forEach(function (btn) {
        btn.addEventListener('click', function () {
            applyTranslations(this.getAttribute('data-lang'));
        });
    });

    // ---- Back to Top ----
    const backToTopBtn = document.getElementById('btn-back-to-top');
    if (backToTopBtn) {
        window.addEventListener('scroll', function () {
            backToTopBtn.classList.toggle('visible', window.scrollY > 300);
        });
        backToTopBtn.addEventListener('click', function () {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ---- Star Ratings ----
    document.querySelectorAll('.star-rating-wrapper').forEach(wrapper => {
        const stars = wrapper.querySelectorAll('.star-label');

        stars.forEach((star, index) => {
            star.addEventListener('click', function () {
                const value = this.getAttribute('data-value');
                const radioName = wrapper.getAttribute('data-name');
                const radio = document.querySelector(
                    `input[name="${radioName}"][value="${value}"]`
                );
                if (radio) radio.checked = true;

                stars.forEach((s, i) => {
                    s.classList.toggle('active', i <= index);
                });
            });

            star.addEventListener('mouseenter', function () {
                stars.forEach((s, i) => {
                    s.classList.toggle('hover', i <= index);
                });
            });

            star.addEventListener('mouseleave', function () {
                stars.forEach(s => s.classList.remove('hover'));
            });
        });
    });

    // ---- Smooth scroll for anchor links ----
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ---- Auto-dismiss alerts after 8 seconds ----
    document.querySelectorAll('.alert-dsm').forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(() => alert.remove(), 300);
        }, 8000);
    });

    // ---- Animate elements on scroll ----
    const observerOptions = { threshold: 0.1, rootMargin: '0px 0px -50px 0px' };
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.quick-card, .program-card, .news-card, .estab-card').forEach(el => {
        observer.observe(el);
    });

    // ---- Navbar active link based on current path ----
    const currentPath = window.location.pathname;
    document.querySelectorAll('.dsm-navbar .nav-link').forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPath || (href !== '/' && currentPath.startsWith(href))) {
            link.classList.add('active');
        }
    });
});
