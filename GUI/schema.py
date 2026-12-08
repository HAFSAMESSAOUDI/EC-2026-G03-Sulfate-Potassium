"""Schéma interactif du procédé (HTML, CSS, JavaScript)."""

def schema_html(res, schoenite, kcl, water, recycle):
    nodes = [
        (150, "MIX-1", "Mélangeur", f"Alimentation fraîche : {schoenite + kcl + water:.2f} kg/h (schoénite {schoenite:.2f}, KCl {kcl:.2f}, eau {water:.2f})."),
        (330, "RCONV-1", "Réacteur", f"Avancement : {res['xi']:.5f} kmol/h. Conversion de la schoénite : {res['conversion']:.3f} %. Limitant : {res['limiting']}."),
        (510, "CS-1", "Séparateur", f"Produit K₂SO₄ : {res['product']:.3f} kg/h. Liqueur mère : {res['mother']:.3f} kg/h."),
        (690, "SPL-1", "Diviseur", f"Recyclage : {res['recycle']:.3f} kg/h ({recycle:.0%}). Purge : {res['purge']:.3f} kg/h."),
    ]
    boxes = "".join(
        f'<g class="n" tabindex="0" data-i="{d}"><rect x="{x}" y="70" width="110" height="64" rx="10"/>'
        f'<text x="{x+55}" y="98" class="t">{tag}</text><text x="{x+55}" y="118">{name}</text></g>'
        for x, tag, name, d in nodes)
    return f"""<style>
body{{margin:0;font-family:'IBM Plex Sans',sans-serif;color:#14213D;background:#fff}}
.w{{overflow-x:auto}} svg{{width:100%;min-width:640px}} text{{font-size:13px;text-anchor:middle;fill:#14213D}}
.t{{font-weight:700}} .n{{cursor:pointer}} .n rect{{fill:#fff;stroke:#14213D;stroke-width:2}}
.n:hover rect,.n.on rect{{fill:#EDE7FB;stroke:#6D4AC4}}
.f{{fill:none;stroke:#6D4AC4;stroke-width:2.5;stroke-dasharray:8 5;animation:m 1s linear infinite}}
@keyframes m{{to{{stroke-dashoffset:-13}}}} @media(prefers-reduced-motion:reduce){{.f{{animation:none}}}}
#d{{padding:12px;background:#F0ECFA;border-radius:8px;font-size:14px}}
</style><div class="w"><svg viewBox="0 0 900 240" role="img" aria-label="Procédé K2SO4">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6D4AC4"/></marker></defs>
<g marker-end="url(#a)"><path class="f" d="M20 102H150"/><path class="f" d="M260 102H330"/><path class="f" d="M440 102H510"/>
<path class="f" d="M620 102H690"/><path class="f" d="M800 102H885"/><path class="f" d="M565 70V30H700"/>
<path class="f" d="M745 134V200H205V134"/></g>
<text x="75" y="90">Alimentation</text><text x="780" y="34">K₂SO₄ {res['product']:.2f} kg/h</text>
<text x="845" y="90">Purge</text><text x="845" y="122">{res['purge']:.2f} kg/h</text>
<text x="475" y="220">Recyclage {res['recycle']:.2f} kg/h</text>{boxes}</svg></div>
<div id="d">Cliquez sur un équipement pour afficher ses résultats.</div>
<script>document.querySelectorAll('.n').forEach(n=>{{const s=()=>{{document.querySelectorAll('.n').forEach(m=>m.classList.remove('on'));
n.classList.add('on');document.getElementById('d').textContent=n.dataset.i}};n.onclick=s;n.onfocus=s}})</script>"""
