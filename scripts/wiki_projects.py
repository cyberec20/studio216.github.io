"""Explicit Wiki project registry and publication boundary."""
APPROVED_PROJECTS = ("dentitrace", "wattswise")
WATTSWISE_CANDIDATE = ("dentitrace", "wattswise")
PROJECTS = {
 "dentitrace": {"name":"DentiTrace","version":"v1.0.3","logo":"dentitrace/assets/logo.webp","preview_logo":"dentitrace-logo.webp","product_url":"https://dentitrace.studios216.com/","footer":[("Product information",""),("FAQ","faq"),("Pricing","pricing"),("Terms","terms"),("Privacy","privacy"),("Refund Policy","refund-policy")],"perspective":"Capabilities and clinical workflows"},
 "wattswise": {"name":"WattsWise","version":"v1.0.5 source","logo":"assets/logo.jpg","preview_logo":"wattswise-logo.jpg","product_url":"https://studios216.com/wattswise/","install_url":"https://play.google.com/store/apps/details?id=com.franklinrodriguez.wattwise","install_label":"Install on Google Play","footer":[("Product information",""),("Privacy","privacy.html"),("Data deletion","data-deletion.html")],"perspective":"Electrical calculators and connected workflows"},
}
def check_projects(projects):
    projects=tuple(projects)
    if projects not in (APPROVED_PROJECTS,WATTSWISE_CANDIDATE,("dentitrace",),("wattswise",)):
        raise ValueError("Unknown Wiki project selection")
    return projects
def selected_projects(candidate=False):
    return WATTSWISE_CANDIDATE if candidate else APPROVED_PROJECTS
