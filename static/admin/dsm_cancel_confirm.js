/* ==========================================================
   Confirmación al cancelar la creación de un usuario (admin)
   ========================================================== */
(function () {
    'use strict';

    var config = window.DSM_ADMIN_CANCEL || {};
    var overlay = null;
    var lastFocused = null;
    var destination = null;

    function crearModal() {
        if (overlay) return overlay;

        overlay = document.createElement('div');
        overlay.className = 'dsm-modal-overlay';
        overlay.setAttribute('role', 'dialog');
        overlay.setAttribute('aria-modal', 'true');
        overlay.setAttribute('aria-labelledby', 'dsm-modal-title');
        overlay.setAttribute('aria-describedby', 'dsm-modal-desc');

        overlay.innerHTML =
            '<div class="dsm-modal" role="document">' +
                '<div class="dsm-modal-header">' +
                    '<span class="dsm-modal-icon" aria-hidden="true">!</span>' +
                    '<h2 class="dsm-modal-title" id="dsm-modal-title">¿Seguro que desea cancelar?</h2>' +
                '</div>' +
                '<div class="dsm-modal-body" id="dsm-modal-desc">' +
                    '<p>Se perderán todos los datos que haya ingresado para crear el nuevo usuario.</p>' +
                    '<p class="dsm-modal-hint">Si cancela ahora, tendrá que escribir todo nuevamente.</p>' +
                '</div>' +
                '<div class="dsm-modal-actions">' +
                    '<button type="button" class="dsm-modal-btn dsm-modal-btn-secondary" data-dsm-modal-no>No, continuar</button>' +
                    '<button type="button" class="dsm-modal-btn dsm-modal-btn-danger" data-dsm-modal-si>Sí, cancelar</button>' +
                '</div>' +
            '</div>';

        document.body.appendChild(overlay);

        overlay.addEventListener('click', function (event) {
            if (event.target === overlay) cerrarModal();
        });

        overlay.querySelector('[data-dsm-modal-no]').addEventListener('click', cerrarModal);
        overlay.querySelector('[data-dsm-modal-si]').addEventListener('click', function () {
            var url = destination || config.changelistUrl;
            if (url) window.location.href = url;
        });

        document.addEventListener('keydown', function (event) {
            if (!overlay.classList.contains('dsm-modal-open')) return;
            if (event.key === 'Escape') {
                event.preventDefault();
                cerrarModal();
            }
        });

        return overlay;
    }

    function abrirModal(url) {
        crearModal();
        destination = url || config.changelistUrl;
        lastFocused = document.activeElement;
        overlay.classList.add('dsm-modal-open');
        document.body.style.overflow = 'hidden';
        var botonNo = overlay.querySelector('[data-dsm-modal-no]');
        if (botonNo) botonNo.focus();
    }

    function cerrarModal() {
        if (!overlay) return;
        overlay.classList.remove('dsm-modal-open');
        document.body.style.overflow = '';
        destination = null;
        if (lastFocused && typeof lastFocused.focus === 'function') {
            lastFocused.focus();
        }
    }

    function interceptar(link) {
        if (!link || link.dataset.dsmConfirmado === '1') return;
        link.dataset.dsmConfirmado = '1';
        link.addEventListener('click', function (event) {
            if (event.defaultPrevented) return;
            if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
                return;
            }
            event.preventDefault();
            abrirModal(link.getAttribute('href'));
        });
    }

    function iniciar() {
        if (!config.isAdd) return;

        // Botón "Cancelar" que agrega submit_line.html.
        document.querySelectorAll('[data-dsm-cancel]').forEach(interceptar);

        // Por si el admin muestra el enlace "Close" en una ventana emergente.
        document.querySelectorAll('.submit-row a.closelink').forEach(interceptar);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', iniciar);
    } else {
        iniciar();
    }
})();
