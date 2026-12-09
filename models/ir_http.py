"""Session info for the web client: which forms balance their two field columns."""

from odoo import models

BALANCED_FORMS_PARAM = "Jinasena_All.balanced_form_models"


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    def session_info(self):
        """``jin_balanced_form_models``: the system parameter as text. Empty or not
        set: the pilot forms (static/src/form_balance); a comma-separated list of
        models: those; ``all``: every form; ``off``: none."""
        result = super().session_info()
        result["jin_balanced_form_models"] = (
            self.env["ir.config_parameter"].sudo().get_param(BALANCED_FORMS_PARAM) or ""
        )
        return result
