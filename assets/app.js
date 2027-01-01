"use strict";

function calcular(v){
  const travessia=v.tenant!==v.dono;
  return {titulo:travessia?"Travessia negada":"Acesso do próprio tenant",
    selo:travessia?"isolamento provado":"caminho feliz",
    linhas:["Chamada: tenant "+v.tenant+" pediu "+v.recurso+" do tenant "+v.dono+".",
    travessia?"O gateway nega e registra a chamada exata que tentou vazar."
      :"Permitido porque quem chama é o dono do recurso.",
    "Bateria completa no servidor MCP: listar, chamar e ler credencial do outro tenant."]};
}

function mostrarCarregando() {
  const caixa = document.getElementById("resultado");
  caixa.dataset.estado = "carregando";
  caixa.setAttribute("aria-busy", "true");
  caixa.replaceChildren();
  const p = document.createElement("p");
  p.className = "carregando";
  p.textContent = "Carregando a conferência de isolamento...";
  caixa.append(p);
}
function mostrarVazio() {
  const caixa = document.getElementById("resultado");
  caixa.dataset.estado = "vazio";
  caixa.removeAttribute("aria-busy");
  caixa.replaceChildren();
  const p = document.createElement("p");
  p.className = "vazio";
  p.textContent = "Nenhum recurso informado: preencha o recurso pedido, por exemplo beta-busca, e calcule de novo.";
  caixa.append(p);
}
function mostrar(r) {
  const caixa0 = document.getElementById("resultado");
  caixa0.dataset.estado = r.erro ? "erro" : "sucesso";
  caixa0.removeAttribute("aria-busy");
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  if (!document.getElementById("f-recurso").value.trim()) { mostrarVazio(); return; }
  mostrarCarregando();
  setTimeout(() => mostrar(calcular({
    tenant: document.getElementById("f-tenant").type === "checkbox" ? document.getElementById("f-tenant").checked : document.getElementById("f-tenant").value,
    dono: document.getElementById("f-dono").type === "checkbox" ? document.getElementById("f-dono").checked : document.getElementById("f-dono").value,
    recurso: document.getElementById("f-recurso").type === "checkbox" ? document.getElementById("f-recurso").checked : document.getElementById("f-recurso").value
  })), 180);
});
mostrar(calcular({
    tenant: document.getElementById("f-tenant").type === "checkbox" ? document.getElementById("f-tenant").checked : document.getElementById("f-tenant").value,
    dono: document.getElementById("f-dono").type === "checkbox" ? document.getElementById("f-dono").checked : document.getElementById("f-dono").value,
    recurso: document.getElementById("f-recurso").type === "checkbox" ? document.getElementById("f-recurso").checked : document.getElementById("f-recurso").value
}));
