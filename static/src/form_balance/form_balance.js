/** @odoo-module */
// Forms: a block of two field columns (an outer group of exactly two untitled inner
// groups) is shown as one list flowing into two balanced columns - the browser splits
// it by visible height, so hidden fields take no space and both sides end level.
// Fields keep their order (left column's, then right column's). The CSS
// (form_balance.scss) does the layout; this only marks the blocks.
// Which forms: system parameter Jinasena_All.balanced_form_models (session info).
import { patch } from "@web/core/utils/patch";
import { OuterGroup } from "@web/views/form/form_group/form_group";
import { session } from "@web/session";

// pilot: Request for Quotation / Purchase Order, Sales Order, Transfer, Manufacturing Order
const PILOT_MODELS = ["purchase.order", "sale.order", "stock.picking", "mrp.production"];

function isBalanced(resModel) {
    const setting = (session.jin_balanced_form_models || "").trim();
    if (!resModel || setting === "off") {
        return false;
    }
    if (setting === "all") {
        return true;
    }
    const models = setting ? setting.split(",").map((m) => m.trim()) : PILOT_MODELS;
    return models.includes(resModel);
}

patch(OuterGroup.prototype, {
    get allClasses() {
        const classes = super.allClasses || "";
        const resModel = this.env.model && this.env.model.root && this.env.model.root.resModel;
        if (this.getItems().length === 2 && isBalanced(resModel)) {
            return `${classes} o_jin_balanced`;
        }
        return classes;
    },
});
