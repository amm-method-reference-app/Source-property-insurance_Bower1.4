var Pins = window.Pins || {};
Pins.dom = (function ($) {
    /* PINS Quote Desk - the only module that touches the DOM (jQuery 1.11.1, installed by Bower). */
    var M = {};

    M.ready = function (fn) { $(fn); };

    M.setHtml = function (id, html) { $('#' + id).html(html); };

    M.val = function (id) {
        var v = $('#' + id).val();
        return (v === undefined || v === null) ? '' : String(v);
    };

    M.setVal = function (id, value) { $('#' + id).val(value); };

    /* one delegated click handler on a container: fn(action, index) for the nearest element carrying data-act */
    M.onClick = function (id, fn) {
        $('#' + id).on('click', '[data-act]', function () {
            if (this.disabled) { return; }
            fn($(this).attr('data-act'), $(this).attr('data-idx'));
        });
    };

    return M;
}(jQuery));
