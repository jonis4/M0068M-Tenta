# AI_A: visuell kontroll mot pdf (steg 5)
Granskare: V4, 2026-12-19.

Allmänt: uppgiftsbilderna är tenta_A_s2.png (uppg. 1–3) och tenta_A_s3.png (uppg. 4–6); tenta_A_s1.png är försättsbladet (sex uppgifter om totalt 30 poäng). Lösningen är losning_A_s1.png (snabbsvar) och losning_A_s2–s7.png. Uppgift 2, 3 och 5 har ingen "(5p)" i rubriken i pdf:en, men deluppgifternas poäng summerar till 5 och totalen 30 på sex uppgifter ger 5. Det räknas inte som fynd. Alla slutsvar har dessutom räknats om för hand och stämmer.

## AI_A_u1
Bilder: tenta_A_s1.png, tenta_A_s2.png, losning_A_s1.png, losning_A_s2.png
- Uppgiftstext: OK ($f(x,y)=4x^2+y^2-6y$, $K: 4x^2+y^2\le 16,\ y\ge 0$)
- Poäng och deluppgifter: OK (5p i rubriken, inga deluppgifter)
- Officiellt svar: OK (Svar-raden ordagrant: "Det största värdet är $f(\pm2,0)=16$, det minsta är $f(0,3)=-9$.")
- Korrekt svar: OK (samma värden; snabbsvaret säger också $f_{\max}=16$, $f_{\min}=-9$)
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u1 text=OK poang=OK svar=OK

## AI_A_u2
Bilder: tenta_A_s2.png, losning_A_s1.png, losning_A_s2.png, losning_A_s3.png
- Uppgiftstext: OK ($f=x^3-3x^2+3xy-y^2$, $D_{\mathbf u}f(2,1)$, a/b-texterna lika)
- Poäng och deluppgifter: OK (a 2p, b 3p; summa 5)
- Officiellt svar: OK (a: $\mathbf u=\frac{1}{\lVert\nabla f(2,1)\rVert}\nabla f(2,1)=\frac15(3,4)^T$ och "detta största värde är $\lVert\nabla f(2,1)\rVert=5$", losning_A_s3; b: båda meningarna om negativt definit/lokal maxpunkt $(0,0)$, $f(0,0)=0$, och indefinit med $Q(1,0)=-3<0$, $Q(1,1)=1>0$, sadelpunkt $(\tfrac12,\tfrac34)$ står ordagrant)
- Korrekt svar: OK (snabbsvar 2a $\mathbf u=\frac15(3,4)$, största värdet 5; 2b $(0,0)$ lokal maxpunkt, $(\tfrac12,\tfrac34)$ sadelpunkt)
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u2 text=OK poang=OK svar=OK

## AI_A_u3
Bilder: tenta_A_s2.png, losning_A_s1.png, losning_A_s3.png, losning_A_s4.png
- Uppgiftstext: OK (a: $\iint_\Omega x\sin(2x-y)\,dA$, $\Omega: 0\le x+y\le 2,\ 0\le 2x-y\le 3$, ledningen $u=x+y$, $v=2x-y$; b: $\iiint_D(2z+y^3e^{xz})\,dV$, $D:\sqrt{x^2+y^2}\le z\le\sqrt{8-x^2-y^2}$)
- Poäng och deluppgifter: OK (a 3p, b 2p)
- Officiellt svar: OK (a: sista raden $\frac{2(1+\sin3-4\cos3)}{9}$; b: sista raden $2\pi(16-8)=16\pi$, losning_A_s4)
- Korrekt svar: OK (snabbsvar 3a och 3b lika)
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u3 text=OK poang=OK svar=OK

## AI_A_u4
Bilder: tenta_A_s3.png, losning_A_s1.png, losning_A_s5.png
- Uppgiftstext: OK ($z=4-x^2-y^2$, $z\ge0$, normal snett uppåt, $\mathbf F=(x^3+e^{yz},\ y^3+\cos(xz),\ 2-z)$, ledning Gauss sats)
- Poäng och deluppgifter: OK (5p i rubriken, inga deluppgifter)
- Officiellt svar: OK (sista raden $24\pi-(-8\pi)=32\pi$)
- Korrekt svar: OK (snabbsvar "Flödet genom $Y$ är $32\pi$")
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u4 text=OK poang=OK svar=OK

## AI_A_u5
Bilder: tenta_A_s3.png, losning_A_s1.png, losning_A_s6.png
- Uppgiftstext: OK ($\mathbf F=(2xy+z^3,\ x^2+az,\ 3xz^2+2y)$; $\gamma$: $x=1+t$, $y=t^2$, $z=\sin(\pi t/2)$, $0\le t\le1$, från $(1,0,0)$ till $(2,1,1)$)
- Poäng och deluppgifter: OK (a 1p, b 2p, c 2p)
- Officiellt svar: OK (a "precis när $a=2$"; b "$\varphi(x,y,z)=x^2y+xz^3+2yz$"; c "$(4+2+2)-0=8$")
- Korrekt svar: OK (snabbsvar 5a $a=2$, 5b $\varphi=x^2y+xz^3+2yz$, 5c $8$; tillägget "plus en godtycklig konstant" i korrekt_md är en korrekt precisering, inte en annan sak)
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u5 text=OK poang=OK svar=OK

## AI_A_u6
Bilder: tenta_A_s3.png, losning_A_s1.png, losning_A_s6.png, losning_A_s7.png
- Uppgiftstext: OK (integranden $(e^{x^2}-2x^2y)\,dx+(2x+xy^2+\cos(y^3))\,dy$, halvringen $1\le x^2+y^2\le4,\ y\ge0$, orienteringstexten och $\mathbf F$ lika)
- Poäng och deluppgifter: OK (5p i rubriken, inga deluppgifter)
- Officiellt svar: OK (sista raden $3\pi+\frac{45\pi}{8}=\frac{69\pi}{8}$, losning_A_s6)
- Korrekt svar: OK (snabbsvar $\frac{69\pi}{8}$)
- Anmärkningar vid konvertering: finns inga

RESULTAT AI_A_u6 text=OK poang=OK svar=OK
