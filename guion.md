# Guion del vídeo: Berkeley contra los infinitesimales
**Asignatura:** Historia de las Matemáticas (4.º del Grado) · Curso 2026–2027 · Tema 11  
**Participantes:** Héctor, David y Álvaro  
**Duración objetivo:** 12:30 (estrictamente dentro del rango 10:00–15:00)  
**Ritmo estimado:** ~140 palabras/minuto (~1.750 palabras habladas)

---

## Estructura y reparto de tiempos

| Parte | Contenido | Timestamp | Duración |
|---|---|---|---|
| **1. Contexto histórico** | Problema, protagonistas, 1704–1735, crítica teológica y matemática | `00:00 – 01:55` | 1:55 |
| **2. Fuente primaria en pantalla** | Lectura comentada de Newton (1704) y Berkeley (1734), qué dice vs. qué atribuimos | `01:55 – 04:25` | 2:30 |
| **3. Reconstrucción matemática** | Fluxión de $x^n$, objeción de $o=0$, Jurin vs. Robins, $\varepsilon$-$\delta$ y análisis no estándar | `04:25 – 09:20` | 4:55 |
| **4. Qué vino después** | Maclaurin, por qué tardó un siglo (Grabiner 1983), Cauchy y Weierstrass | `09:20 – 11:25` | 2:05 |
| **5. Bibliografía y cierre** | Bibliografía primaria y secundaria en pantalla (libro, sección/proposición, página) | `11:25 – 12:30` | 1:05 |

---

## Parte 1: Contexto histórico (`00:00 – 01:55`)

`[ESCENA 1: Portada animada con título "Berkeley contra los infinitesimales (1734)", subtítulo "Historia de las Matemáticas · Tema 11" y línea temporal 1687–1704–1734–1735–1821. Transición a mapa conceptual con los protagonistas: Isaac Newton, George Berkeley, James Jurin y Benjamin Robins.]`

**[00:00] Héctor:** En 1734, el filósofo y obispo irlandés George Berkeley publicó un panfleto que sacudió las matemáticas británicas: *The Analyst*, subtitulado *Un discurso dirigido a un matemático infiel*. ¿Qué hacía un obispo atacando el cálculo de Isaac Newton?

**[00:18] David:** Para entenderlo, hay que situarse a principios del siglo XVIII. Newton, en sus *Principia* de 1687 y sobre todo en la introducción de *De quadratura curvarum* de 1704, y Leibniz en el continente, habían creado una herramienta prodigiosa: el cálculo de fluxiones y diferenciales. Con ella resolvían tres problemas fundamentales de la geometría y la física: hallar rectas tangentes a curvas, calcular velocidades instantáneas y determinar áreas bajo curvas, lo que llamaban cuadraturas.

**[00:48] Álvaro:** El éxito práctico del método era indiscutible, pero sus fundamentos eran oscuros. Mientras la escuela de Leibniz operaba con diferenciales $dx$ infinitamente pequeños, Newton afirmaba evitar los infinitesimales hablando de "cantidades fluentes", "fluxiones" —las velocidades con que esas cantidades cambian— y "razones primeras y últimas de incrementos evanescentes".

**[01:12] Héctor:** Y aquí entra el doble filo de Berkeley. Su destinatario —tradicionalmente identificado con el astrónomo Edmond Halley— presumía de rechazar los misterios de la religión cristiana por falta de evidencia racional. Berkeley le devuelve el golpe con una pregunta incisiva: ¿era su crítica teológica, matemática o ambas?

**[01:32] David:** Ambas cosas. Su motivación era apologética: mostrar que los matemáticos librepensadores aceptaban conceptos tan oscuros y contradictorios como cualquier misterio de la fe. Pero su herramienta fue una crítica lógico-matemática impecable que desnudó una contradicción real en la forma de calcular derivadas, y desató una polémica inmediata con defensores de Newton como James Jurin en 1734 y Benjamin Robins en 1735.

---

## Parte 2: Lectura comentada de la fuente primaria (`01:55 – 04:25`)

`[ESCENA 2: En pantalla aparece el texto original de Newton, Introductio ad Quadraturam Curvarum (1704, pp. 165–167, traducción inglesa de J. Harris, 1710), resaltando secuencialmente las líneas clave mientras se muestran las fórmulas x -> x + o y x^n -> (x+o)^n.]`

**[01:55] Álvaro:** Veamos exactamente qué escribió Newton en la introducción de *De quadratura curvarum*, publicada en 1704 como apéndice de su *Opticks*. En pantalla tenemos el pasaje clásico, páginas 165 a 167 de la edición original. Newton dice: *"Let the Quantity $x$ flow uniformly, and let the Fluxion of $x^n$ be to be found."* Es decir: fluya uniformemente la cantidad $x$, y búsquese la fluxión de $x^n$.

**[02:21] David:** A continuación, Newton introduce un incremento $o$: en el tiempo en que $x$ pasa a $x + o$, la potencia $x^n$ pasa a $(x+o)^n$, que desarrolla mediante series infinitas. Toma los incrementos, los divide por $o$ y concluye: *"Now let those Augments vanish and their ultimate Ratio will be the Ratio of $1$ to $nx^{n-1}$."* ("Ahora dejemos que esos aumentos se desvanezcan y su razón última será la razón de $1$ a $nx^{n-1}$").

**[02:49] Héctor:** Fijémonos en algo crucial para no caer en anacronismos: distinguir entre lo que Newton dice literalmente y lo que nosotros le atribuimos hoy. Newton no está definiendo un límite funcional moderno con $\varepsilon$ y $\delta$, ni ve la derivada como una función de $x$. Él piensa en magnitudes geométricas que fluyen en el tiempo y en proporciones entre velocidades. De hecho, en ese mismo texto afirma que su método de razones primeras y últimas evita introducir figuras infinitamente pequeñas.

`[ESCENA 3: Transición al texto de George Berkeley, The Analyst (1734), mostrando citas literales de las Secciones XIII, XIV, XV y XXXV en inglés original con resaltado de frases clave.]`

**[03:18] Álvaro:** Ahora leamos la réplica exacta de Berkeley en *The Analyst* de 1734. En las Secciones XIII y XIV, Berkeley cita casi palabra por palabra el cálculo de Newton para $x^n$ y señala el punto neurálgico. Leemos en la Sección XIV: *"Hitherto I have supposed that $x$ flows, that $x$ hath a real Increment, that $o$ is something... I now beg leave to make a new Supposition contrary to the first, i. e. I will suppose that there is no Increment of $x$, or that $o$ is nothing; which second Supposition destroys my first... I do nevertheless beg leave to retain $nx^{n-1}$."*

**[03:54] Héctor:** Y en la Sección XV remata el principio lógico: *"Nothing is plainer than that no just Conclusion can be directly drawn from two inconsistent Suppositions."* Si destruyes la hipótesis inicial de que $o$ es algo, debes destruir también todas sus consecuencias y empezar de nuevo.

**[04:08] David:** Por eso, en la célebre Sección XXXV, Berkeley pregunta con ironía sobre estos incrementos evanescentes: *"They are neither finite Quantities nor Quantities infinitely small, nor yet nothing. May we not call them the Ghosts of departed Quantities?"* — "¿No podríamos llamarlos los fantasmas de cantidades difuntas?"

---

## Parte 3: Reconstrucción matemática (`04:25 – 09:20`)

`[ESCENA 4: Pizarra matemática animada. A la izquierda, la curva y = x^n con una secante entre (x, x^n) y (x+o, (x+o)^n) que se aproxima a la tangente. A la derecha, el desarrollo algebraico paso a paso de Newton.]`

### 3.1. El cálculo de Newton y el paso atacado por Berkeley (`04:25 – 05:55`)

**[04:25] David:** Reconstruyamos paso a paso el argumento de Newton en sus propios términos y veamos qué deja sin justificar. Partimos de la cantidad fluente $x$ y de su potencia $x^n$. En un intervalo de tiempo pequeño, $x$ recibe un incremento $o$ y se convierte en $x + o$.

**[04:42] Héctor:** Entonces $x^n$ se convierte en $(x+o)^n$. Usando el teorema del binomio en forma de serie infinita, Newton escribe:
$$(x+o)^n = x^n + n o x^{n-1} + \frac{n(n-1)}{2} o^2 x^{n-2} + \dots$$
Aquí ya hay un primer paso sin justificar: Newton aplica la expansión binomial como si convergiera automáticamente para cualquier $n$, incluso fraccionario o negativo, sin acotar el resto.

**[05:09] Álvaro:** Luego resta los valores originales para obtener los dos incrementos simultáneos: el incremento de $x$ es $o$, y el incremento de $x^n$ es $n o x^{n-1} + \frac{n(n-1)}{2} o^2 x^{n-2} + \dots$. Para comparar sus velocidades, forma la razón entre ambos y divide por el divisor común $o$:
$$1 \quad \text{a} \quad n x^{n-1} + \frac{n(n-1)}{2} o x^{n-2} + \dots$$
Este paso exige, de forma obligatoria, que $o \neq 0$.

**[05:38] David:** Y en el paso final, Newton dice: "hagamos que los incrementos se desvanezcan", es decir, hacemos $o = 0$, con lo que desaparecen todos los términos con $o$ y queda la razón $1$ a $n x^{n-1}$. Ahí ataca Berkeley: primero supones $o \neq 0$ para dividir por $o$, y luego supones $o = 0$ para eliminar los términos sobrantes. Si $o = 0$ desde el principio, tendrías $0/0$ y no podrías deducir nada.

### 3.2. Jurin (1734) frente a Robins (1735) sobre las razones últimas (`05:55 – 07:15`)

`[ESCENA 5: Comparación visual dividida en dos columnas: "James Jurin (1734)" con un punto móvil alcanzando el límite en el instante t_0, frente a "Benjamin Robins (1735)" con la razón aproximándose a un valor fijo L dentro de una banda cada vez más estrecha sin alcanzarlo jamás.]`

**[05:55] Álvaro:** ¿Cómo respondieron los newtonianos? El primero fue James Jurin, bajo el seudónimo *Philalethes Cantabrigiensis*, en *Geometry No Friend to Infidelity* (1734, páginas 51 a 55). Para Jurin, los incrementos evanescentes deben entenderse *en el punto mismo en que dejan de existir*. Es decir, según Jurin, la variable **sí alcanza su límite** en el instante preciso en que el incremento se anula.

**[06:21] David:** ¿Responde Jurin de verdad a Berkeley? No. Hablar de una razón entre incrementos "en el instante en que están dejando de existir" no elimina la paradoja: si ya se anularon, no hay cociente posible; y si aún no se han anulado, $o$ sigue siendo no nulo. Es exactamente el "fantasma" que Berkeley denunciaba.

**[06:40] Héctor:** Mucho más profunda fue la respuesta de Benjamin Robins en 1735, en su *Discourse Concerning the Nature and Certainty of Sir Isaac Newton's Methods of Fluxions*, párrafos 124 y 125. Robins define la razón última como una proporción fija a la que la razón variable se aproxima continuamente, pudiendo acercarse más que a cualquier otra proporción asignable, **pero sin alcanzarla ni sobrepasarla jamás**.

**[07:03] Álvaro:** Para Robins, la variable **no alcanza** su límite; el límite no es el último valor de una división por cero, sino una cota fija de aproximación. Robins sí esquiva la contradicción lógica de Berkeley, aunque todavía carece de una aritmética formal de los números reales para demostrar que ese límite existe siempre.

### 3.3. Traducción moderna $\varepsilon$-$\delta$ y análisis no estándar (`07:15 – 09:20`)

`[ESCENA 6: Animación de la definición ε-δ sobre la función f(o) = ((x+o)^n - x^n)/o. Se muestra una banda horizontal de ancho 2ε alrededor de nx^{n-1} y una banda vertical perforada 0 < |o| < δ que excluye explícitamente o = 0.]`

**[07:15] Héctor:** Traduzcamos ahora la prueba de Newton a la notación moderna $\varepsilon$-$\delta$. Queremos probar que, para $n \in \mathbb{N}$ y $x$ fijo:
$$\lim_{o \to 0} \frac{(x+o)^n - x^n}{o} = n x^{n-1}.$$
Esto significa que, para todo $\varepsilon > 0$, existe $\delta > 0$ tal que si $0 < |o| < \delta$, entonces:
$$\left| \frac{(x+o)^n - x^n}{o} - n x^{n-1} \right| < \varepsilon.$$

**[07:47] Álvaro:** Fijémonos en por qué desaparece la objeción de Berkeley. La condición $0 < |o| < \delta$ garantiza que $o \neq 0$ en todo momento: nunca dividimos por cero. Para $o \neq 0$, el cociente es exactamente $n x^{n-1} + o \cdot P(x,o)$, donde $P(x,o)$ es un polinomio acotado en $|o| < 1$. Basta elegir $\delta = \min\{1, \varepsilon / M\}$ (siendo $M$ una cota de $|P(x,o)|$) para que la diferencia sea menor que $\varepsilon$.

**[08:16] David:** ¿Qué se gana y qué se pierde al traducir a $\varepsilon$-$\delta$? Se gana rigor deductivo absoluto: desaparecen los "fantasmas", la contradicción de $o \neq 0$ y $o = 0$, y cualquier dependencia de metáforas físicas sobre movimiento o tiempo. Pero se pierde la intuición cinemática original de Newton —pensar la derivada como velocidad instantánea— y la agilidad heurística de operar directamente con incrementos infinitesimales.

`[ESCENA 7: Esquema de los números hiperreales *R con una lupa haciendo zoom en torno a 0 para mostrar un infinitesimal ε != 0, y la proyección de parte estándar st(nx^{n-1} + ε(...)) = nx^{n-1}.]`

**[08:41] Héctor:** Y aquí surge una pregunta fascinante: ¿rehabilita el análisis no estándar de Abraham Robinson (1966) el argumento original? En los números hiperreales ${}^*\mathbb{R}$, sí existen infinitesimales $\varepsilon \neq 0$. Como $\varepsilon$ no es cero, dividir por $\varepsilon$ es completamente lícito:
$$\frac{(x+\varepsilon)^n - x^n}{\varepsilon} = n x^{n-1} + \varepsilon (\dots)$$
Y al tomar la **parte estándar** $\operatorname{st}(\cdot)$, descartamos la parte infinitesimal y obtenemos exactamente $n x^{n-1}$.

**[09:08] David:** Rehabilita, pues, el *procedimiento algebraico* de dividir por un infinitesimal no nulo y desechar términos infinitesimales. Pero no rehabilita literalmente a Newton: Newton no disponía de lógica de primer orden ni del principio de transferencia, y de hecho insistía en no usar infinitesimales.

---

## Parte 4: Qué vino después (`09:20 – 11:25`)

`[ESCENA 8: Línea temporal de 1734 a 1872 con hitos: Maclaurin (1742), Euler/Lagrange (s. XVIII), Cauchy (1821), Weierstrass (1860s-70s), Dedekind/Cantor (1872).]`

**[09:20] Álvaro:** Tras la polémica, Colin Maclaurin publicó en 1742 su *Treatise of Fluxions* (Libro I, capítulos I–II). Maclaurin logró una defensa rigurosa evitando los infinitesimales mediante el antiguo método griego de exhausción: demostró por doble reducción al absurdo que la fluxión no podía ser ni mayor ni menor que $n x^{n-1}$. Sin embargo, su estilo geométrico era tan pesado que apenas sirvió para impulsar el análisis simbólico.

**[09:49] Héctor:** Entonces, si la objeción de Berkeley era de 1734, ¿por qué la respuesta que hoy aceptamos tardó casi un siglo en llegar? Como explica la historiadora Judith Grabiner en su célebre artículo *"Who gave you the epsilon?"* de 1983, hubo tres razones fundamentales.

**[10:05] David:** Primero, en el continente, Euler, Lagrange y Laplace obtenían resultados espectaculares en mecánica y física con el cálculo simbólico; mientras la máquina funcionara, pocos sentían urgencia por detenerse a fundamentarla. Segundo, hacía falta cambiar la mentalidad de la igualdad exacta por la del **álgebra de desigualdades** y la acotación de errores, herramientas que empezaron a madurar a finales del siglo XVIII.

**[10:30] Álvaro:** Fue Augustin-Louis Cauchy quien, en su *Cours d'Analyse* de 1821, dio el paso decisivo: definió el límite en términos de desigualdades —cuando los valores sucesivos se acercan indefinidamente a un valor fijo hasta diferir de él tan poco como se quiera— y lo convirtió en la base de la derivada y la integral.

**[10:51] Héctor:** Aun así, Cauchy seguía usando un lenguaje ligeramente dinámico ("valores sucesivos", "se acercan"). Fue Karl Weierstrass en la década de 1860, junto con la construcción rigurosa de los números reales por Dedekind y Cantor en 1872, quien formuló la definición estática $\varepsilon$-$\delta$ con cuantificadores lógicos puros.

**[11:11] David:** Así, la provocación teológico-filosófica de Berkeley en 1734 acabó convirtiéndose en el mayor catalizador del rigor en el análisis moderno.

---

## Parte 5: Bibliografía en pantalla y cierre (`11:25 – 12:30`)

`[ESCENA 9: Pantalla limpia con la Bibliografía Primaria y Secundaria formateada académicamente, destacando libro, sección/proposición y páginas.]`

**[11:25] Álvaro:** Cerramos mostrando en pantalla la bibliografía primaria y secundaria utilizada, citada por libro, sección, proposición y página.

**[11:33] Héctor:** En las fuentes primarias destacamos *The Analyst* de George Berkeley (1734), en concreto las Secciones I, XIII–XV y XXXV; la introducción a *De quadratura curvarum* de Isaac Newton (1704, páginas 165–167), junto con los *Principia* (Libro I, Sección I y Libro II, Lema II).

**[11:53] David:** Y en la controversia posterior: *Geometry No Friend to Infidelity* de James Jurin (1734, páginas 51–55), el *Discourse* de Benjamin Robins (1735, párrafos 124–126) y el *Treatise of Fluxions* de Colin Maclaurin (1742, Libro I, capítulos I–II).

**[12:09] Álvaro:** Como bibliografía secundaria clave, el artículo de Judith V. Grabiner (1983), *"Who gave you the epsilon? Cauchy and the origins of rigorous calculus"*, y *Non-standard Analysis* de Abraham Robinson (1966, Capítulo III). Muchas gracias por vuestra atención.

`[ESCENA 10: Tarjeta final en pantalla con el listado completo de referencias bibliográficas durante los últimos segundos hasta 12:30:]`

### Referencias mostradas en pantalla

**Fuentes primarias:**
- **Berkeley, G. (1734).** *The Analyst; or, a Discourse Addressed to an Infidel Mathematician*. London: J. Tonson. Secciones I, XIII–XV, XXXV. (Ed. D. R. Wilkins, Trinity College Dublin).
- **Newton, I. (1704).** *Tractatus de Quadratura Curvarum*, Introductio (apéndice de *Opticks*, London, pp. 165–167; trad. inglesa de J. Harris, *Lexicon Technicum*, vol. II, 1710).
- **Newton, I. (1687 / 3.ª ed. 1726).** *Philosophiae Naturalis Principia Mathematica*. Libro I, Sección I (Lemas I–XI) y Libro II, Lema II.
- **Jurin, J. [Philalethes Cantabrigiensis] (1734).** *Geometry No Friend to Infidelity*. London: T. Cooper, pp. 51–55.
- **Robins, B. (1735).** *A Discourse Concerning the Nature and Certainty of Sir Isaac Newton's Methods of Fluxions, and of Prime and Ultimate Ratios*. London: W. Innys & R. Manby, §§ 124–126.
- **Maclaurin, C. (1742).** *A Treatise of Fluxions* (2 vols.). Edinburgh: T. W. & T. Ruddimans, Libro I, Caps. I–II.

**Bibliografía secundaria:**
- **Grabiner, J. V. (1983).** «Who gave you the epsilon? Cauchy and the origins of rigorous calculus». *The American Mathematical Monthly*, 90(3), 185–194.
- **Robinson, A. (1966).** *Non-standard Analysis*. Amsterdam: North-Holland, Cap. III.
