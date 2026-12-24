"""Contas do vídeo ceia-quem-paga (véspera de Natal 2026).
Fonte: InfoPrice (23 a 29/11/2026, varejo do Brasil todo), via Viva, 08/12/2026: ceia para 8 pessoas, 16 itens + peru e chester = R$ 664,41
(R$ 591,14 sem peru e chester). A reportagem não cita bebidas na lista."""
t = 664.41; p = t / 8; m = 1621
print("por pessoa", p, "| quem paga tudo gasta a mais", t - p, "|", (t - p) / m, "do mínimo | total/mínimo", t / m)
