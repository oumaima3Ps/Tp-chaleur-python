# -*- coding: utf-8 -*-
"""Transfert thermique : conduction unidimensionnelle dans une paroi plane."""
# ===== Données =====
S = 10.0 # surface (m²)
e = 0.20 # épaisseur (m) : 20 cm
T1 = 200.0 # face intérieure, x = 0 (°C)
T2 = 30.0 # face extérieure, x = e (°C)
lam = 0.8 # conductivité thermique λ (W·m⁻¹·K⁻¹)
def question(numero, texte):
 print("\n" + "=" * 60)
 print(f"Question {numero} : {texte}")
 print("-" * 60)
def T(x):
 """Température (°C) à la position x (m)."""
 return T1 + (T2 - T1) / e * x
# ===== Question 1 =====
question(1, "Écrire l'équation différentielle générale de la conduction "
 "unidimensionnelle en régime permanent, sans génération "
 "interne de chaleur.")
print("Régime permanent : ∂T/∂t = 0")
print("Sans génération : q = 0")
print("Donc : d²T/dx² = 0")
# ===== Question 2 =====
question(2, "Déterminer le profil de température T(x) dans la paroi.")
C1 = (T2 - T1) / e
C2 = T1
print("En intégrant deux fois : T(x) = C1·x + C2")
print("T(0) = T1 : C2 = T1")
print("T(e) = T2 : C1 = (T2 - T1) / e")
print("Donc : T(x) = T1 + (T2 - T1)/e · x")
print(f"Application numérique : T(x) = {C2:.0f} - {abs(C1):.0f}·x")
# ===== Question 3 =====
question(3, "Déterminer le gradient de température dT/dx.")
gradient = C1
print("dT/dx = (T2 - T1) / e")
print(f"dT/dx = ({T2:.0f} - {T1:.0f}) / {e} = {gradient:.0f} K/m")
# ===== Question 4 =====
question(4, "Déterminer la densité de flux thermique φ (loi de Fourier).")
phi = -lam * gradient
print("φ = -λ · dT/dx")
print(f"φ = -{lam} × ({gradient:.0f}) = {phi:.0f} W/m²")
# ===== Question 5 =====
question(5, "Calculer le débit thermique total Φ traversant la paroi.")
Phi = phi * S
print("Φ = φ × S")
print(f"Φ = {phi:.0f} × {S:.0f} = {Phi:.0f} W = {Phi / 1000:.1f} kW")
# ===== Question 6 =====
question(6, "Déterminer la température au milieu de la paroi.")
x_milieu = e / 2
print(f"x = e/2 = {x_milieu} m")
print(f"T({x_milieu}) = {T1:.0f} - {abs(C1):.0f} × {x_milieu} "
f"= {T(x_milieu):.0f} °C")
