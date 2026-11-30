# Guion del video de presentación

Proyecto 2 – Simulador de una red de distribución de paquetes (INFO1158). Integrantes: Denys
Rodríguez, Paulo Villalobos y David Villegas.

Este guion sigue la rúbrica de la presentación del enunciado y las indicaciones nuevas del
video. Los textos de cada bloque son una guía: conviene decirlos con palabras propias y no
leerlos. Lo que sí debe coincidir exactamente con la pantalla son los números y los nombres de
los botones.

## 1. Qué pide la evaluación

### 1.1 Indicaciones vigentes

| Tema | Enunciado original | Aviso nuevo (vale este) |
|:---|:---|:---|
| Formato | Presentación presencial | Video grabado |
| Duración | Máximo 12 minutos | Entre 10 y 20 minutos |
| Participación | Los tres integrantes | Todos los integrantes |
| Rúbrica | Rúbrica de la presentación (5 criterios) | La misma, como referencia |
| Preguntas | El docente pregunta en vivo | No hay instancia en vivo |
| Entrega | — | Video público; un solo integrante sube el enlace a Educa |

### 1.2 Lo que cada criterio exige en realidad

Cada criterio de la rúbrica es una sola línea, pero el enunciado agrega requisitos que se
evalúan dentro de ella. Si el video no los muestra, el criterio queda incompleto aunque la
explicación general esté bien.

| Criterio de la rúbrica | Requisitos que lleva dentro | Dónde se cubre |
|:---|:---|:---|
| 1. Problema y representación con grafos | Grafo dirigido $G=(V,E)$; capacidad $c$; significado de vértices y arcos; restricciones (sin lazos, repetidos, recíprocos ni aislados); origen y destino con al menos dos caminos; condiciones de un flujo factible | Bloque 1 |
| 2. Elección del algoritmo | Al menos dos alternativas; comparación; justificación con fuentes; implementación propia | Bloque 2 |
| 3. Demostración y visualización | Visualizar la red (centros, rutas, sentido y capacidad); elegir origen y destino; ejecutar el cálculo; ver el flujo máximo, el flujo y la capacidad de cada arco; identificar un corte mínimo y su partición | Bloques 3 y 4 |
| 4. Simulación, comparación e interpretación | Modificación interactiva desde la interfaz (desactivar, cambiar capacidad, agregar); acción de recálculo; comparar tres configuraciones; interpretar las diferencias | Bloque 5 |
| 5. Participación y respuestas a preguntas | Los tres hablan con contenido propio; preguntas sobre el modelo, el algoritmo y el código | Todos los bloques y el Bloque 7 |

### 1.3 Decisiones del guion

- **Duración objetivo: 16 minutos y medio.** Deja margen para no bajar de 10 si se recorta algo al
  editar y para no pasar de 20 si alguien se extiende.
- **Las preguntas del docente se responden en el video.** El criterio 5 evalúa respuestas a
  preguntas y en un video no hay preguntas en vivo. El Bloque 7 responde las preguntas más
  probables sobre el modelo, el algoritmo y el código. Así ese criterio tiene evidencia.
- **La simulación se hace a mano en la interfaz.** Elegir «Modificación 1» en el selector solo
  carga un archivo ya preparado y no demuestra la «simulación interactiva». Por eso las
  modificaciones se hacen con los botones de la barra lateral y la tabla de las tres
  configuraciones se usa al final para comparar.
- **Se muestran las tres modificaciones que exige el enunciado:** desactivar una ruta, cambiar
  una capacidad y agregar una conexión, más una conexión inválida que la app rechaza.
- **Reparto parejo:** Denys y Paulo, unos 5 minutos cada uno; David, unos 6, porque maneja la demostración. Cada uno
  explica lo que hizo en el proyecto.

## 2. Reparto y tiempos

| Bloque | Tema | Quién | Inicio | Duración |
|:---|:---|:---|:---:|:---:|
| 0 | Presentación del grupo | Los tres | 0:00 | 0:45 |
| 1 | Problema y modelo matemático | Denys | 0:45 | 2:15 |
| 2 | Algoritmo: alternativas y elección | Paulo | 3:00 | 2:45 |
| 3 | Corte mínimo | Paulo | 5:45 | 1:00 |
| 4 | Demostración de la aplicación | David | 6:45 | 2:30 |
| 5 | Simulación y comparación | David y Denys | 9:15 | 3:30 |
| 6 | Verificación | Denys | 12:45 | 1:00 |
| 7 | Preguntas sobre el modelo, el algoritmo y el código | Los tres | 13:45 | 2:15 |
| 8 | Cierre | Paulo | 16:00 | 0:30 |
| | **Total** | | | **16:30** |

## 3. Guion por bloques

### Bloque 0 · Presentación del grupo (0:00–0:45)

**En pantalla:** las tres cámaras, o la portada del informe con los tres nombres.

**Denys:**

> Hola. Somos el grupo del Proyecto 2 de Teoría de Grafos y en este video presentamos nuestro
> simulador de una red de distribución de paquetes. Yo soy Denys Rodríguez; coordiné el proyecto,
> hice la modelación de la red y la verificación manual.

**Paulo:**

> Yo soy Paulo Villalobos. Implementé el algoritmo de flujo máximo y el cálculo del corte mínimo.

**David:**

> Y yo soy David Villegas. Hice la interfaz y la simulación de cambios en la red.

**Denys:**

> Vamos a explicar el problema y cómo lo modelamos, por qué elegimos Edmonds–Karp, mostrar la
> aplicación funcionando, simular cambios en la red y, al final, responder las preguntas que
> creemos más importantes sobre el trabajo.

### Bloque 1 · Problema y modelo matemático — Denys (0:45–3:00)

**En pantalla:** la Figura 1.1 del informe, o la app recién abierta sin calcular.

**Denys:**

> Una empresa transporta paquetes desde un centro de origen hasta un destino, pasando por centros
> intermedios. Cada ruta va en un solo sentido y tiene un máximo de paquetes por hora. La pregunta
> es cuántos paquetes por hora pueden llegar como máximo y qué rutas lo están limitando.
>
> Lo modelamos como una red de flujo: un grafo dirigido G igual a V, E. Cada vértice es un centro
> logístico y cada arco es una ruta. Tenemos 11 centros: el origen O; los centros de
> clasificación A, B y C; los de transferencia D, E, F y G; los de consolidación H e I; y el
> destino T. Hay 18 rutas. El enunciado pedía entre 10 y 12 vértices y entre 15 y 20 arcos, así
> que la red cumple.
>
> La función de capacidad c le asigna a cada ruta un entero entre 1 y 12 paquetes por hora; la
> etiqueta de cada flecha es esa capacidad. Además revisamos las restricciones: no hay lazos, no
> hay rutas repetidas, no hay rutas recíprocas entre un mismo par de centros y ningún centro
> queda aislado. El origen es O y el destino es T, y entre ellos hay 12 caminos dirigidos
> distintos; el mínimo pedido era dos.
>
> Un flujo asigna a cada ruta cuántos paquetes transporta, y para ser válido debe cumplir dos
> condiciones: ninguna ruta lleva más que su capacidad ni menos que cero, y en cada centro
> intermedio entra lo mismo que sale, porque los paquetes no se acumulan ni aparecen. El valor del
> flujo es lo que sale del origen. El problema es encontrar el flujo válido de mayor valor.
>
> Un dato que vamos a usar después: desde O salen rutas que suman 31 paquetes por hora y a T
> llegan rutas que suman 29. Veremos que el máximo real es menor que ambos.

### Bloque 2 · Algoritmo: alternativas y elección — Paulo (3:00–5:45)

**En pantalla:** la tabla comparativa del informe (sección 2.4) y después `src/flujo.py`
abierto en el editor, en `buscar_camino_bfs` y `edmonds_karp`.

**Paulo:**

> Para resolver el flujo máximo comparamos dos estrategias. Las dos se basan en el grafo residual,
> que indica cuánto más se puede enviar por cada ruta. Por cada ruta usada aparece además un arco
> inverso, que permite devolver flujo si una decisión anterior no fue buena. Un camino aumentante
> es un camino de O a T en ese grafo residual; se envía por él lo que permita su arco más
> chico, que llamamos cuello de botella, y se repite hasta que no queda ningún camino.
>
> La primera estrategia es Ford–Fulkerson buscando los caminos con búsqueda en profundidad, DFS.
> Su número de iteraciones depende del valor del flujo: el costo es del orden de E por el flujo
> máximo. Si las capacidades son grandes, puede necesitar muchísimas iteraciones aunque bastaran
> dos, y con capacidades irracionales puede no terminar.
>
> La segunda es Edmonds–Karp, que es el mismo método, pero busca el camino con búsqueda en
> anchura, BFS. Así siempre elige el camino con menos arcos. Eso limita las iteraciones a un
> orden de V por E, sin importar las capacidades, y el costo total queda en V por E al cuadrado.
>
> Hay un punto que queremos ser honestos en mostrar: en nuestra red, la cota de Ford–Fulkerson es
> menor, 522 contra 3 564. Pero son cotas del peor caso y con 11 centros los dos terminan al
> instante. Elegimos Edmonds–Karp porque la aplicación deja cambiar capacidades y agregar rutas, y
> queríamos que el tiempo no dependiera de esos valores. Además siempre termina, y como entrega
> caminos cortos, es más fácil seguir el paso a paso y compararlo con la resolución a mano. Nos
> basamos en Cormen y otros, capítulo 26, y en el artículo original de Edmonds y Karp de 1972.
>
> El algoritmo es código propio; no usamos ninguna librería de flujo. Aquí está la búsqueda en
> anchura: usa una cola y guarda el predecesor de cada centro para reconstruir el camino. Y aquí
> el ciclo principal: busca un camino, calcula el cuello de botella, aumenta el flujo y repite. En
> nuestra red encuentra 8 caminos aumentantes; el primero es O, C, G, T, con 5 paquetes por hora.

### Bloque 3 · Corte mínimo — Paulo (5:45–6:45)

**En pantalla:** la sección 3.2 del informe, o `src/corte.py` en `corte_minimo`.

**Paulo:**

> El resultado se respalda con el teorema de flujo máximo y corte mínimo. Un corte separa los
> centros en dos grupos: S, que contiene el origen, y el resto, que contiene el destino. Su
> capacidad es la suma de las rutas que van de S hacia el otro lado. Ningún flujo puede superar
> la capacidad de ningún corte, y el teorema dice que el flujo máximo es igual al corte de
> capacidad mínima.
>
> El corte lo sacamos del mismo resultado. Cuando el algoritmo termina, hacemos una búsqueda desde
> O en el grafo residual final: los centros que todavía se alcanzan forman S. Las rutas que salen
> de S están todas saturadas, por eso su suma es el flujo máximo. Además, el código comprueba que
> la capacidad del corte sea igual al flujo cada vez que calcula; si no coincidiera, avisa con un
> error en vez de mostrar un resultado incorrecto.

### Bloque 4 · Demostración de la aplicación — David (6:45–9:15)

**Antes de grabar:** la app abierta con «Red inicial», origen O, destino T y sin calcular.

**Acción 1.** Mostrar la red sin calcular.

**David:**

> Esta es la aplicación, hecha con Streamlit. Al centro está la red cargada: cada círculo es un
> centro, cada flecha es una ruta con su sentido y el número es su capacidad. En la barra lateral
> se elige el centro de origen y el de destino.

**Acción 2.** Pulsar «Calcular flujo máximo».

**Debe verse:** «Flujo máximo 25 paquetes/h» y «Capacidad del corte 25 paquetes/h».

**David:**

> El flujo máximo es 25 paquetes por hora y la capacidad del corte también es 25, así que los
> dos valores coinciden. En el dibujo, cada etiqueta muestra la capacidad y el flujo de esa ruta;
> por ejemplo, O → A tiene capacidad 12 y lleva 11. Los centros azules son el lado S, los rosados
> el lado del destino y las flechas rojas son las rutas del corte mínimo.

**Acción 3.** Abrir «Detalle del resultado».

**Debe verse:** S = A, B, C, D, E, F, O; T = G, H, I, T; corte: C → G, D → H, E → H, E → I, F → I.

**David:**

> En el detalle está la partición: S tiene a O y los centros de clasificación y transferencia,
> menos G; el otro lado tiene a G, H, I y el destino. La app llama T a ese conjunto, igual que el
> enunciado. Abajo está la tabla con el flujo y la capacidad de cada ruta, y cuáles están en el
> corte. Son cinco rutas: C → G, D → H, E → H, E → I y F → I, y suman 25.
>
> Fíjense en que el límite no está ni en la salida de O, que podría enviar 31, ni en la llegada a
> T, que podría recibir 29. Está en las rutas intermedias.

**Acción 4.** Cambiar «Centro de origen» a A y pulsar «Calcular flujo máximo».

**Debe verse:** flujo máximo 11; S = A; corte: A → D, A → E.

**David:**

> El origen y el destino se pueden cambiar. Si el envío parte desde A, el flujo máximo baja a 11,
> porque de A solo salen dos rutas, de 6 y de 5, y esas dos rutas son el corte.

**Acción 5.** Volver el origen a O y pulsar «Calcular flujo máximo» (vuelve a 25).

### Bloque 5 · Simulación y comparación — David y Denys (9:15–12:45)

**Acción 1.** En «Ruta existente», elegir O → A y pulsar «Desactivar».

**Debe verse:** el aviso «Ruta desactivada.» y el mensaje que pide recalcular.

**David:**

> Ahora simulamos que se interrumpe la ruta O → A. La desactivo desde la barra lateral, sin tocar
> el código. La app avisa que la red cambió, y con «Recalcular flujo» se actualiza.

**Acción 2.** Pulsar «Recalcular flujo» y abrir «Detalle del resultado».

**Debe verse:** flujo y corte 16; S = B, C, F, O; corte: B → D, C → G, F → I.

**David:**

> El flujo baja a 16 y el corte cambia por completo: ahora son B → D, C → G y F → I. Por O → A
> pasaban 11 paquetes, pero el flujo no bajó 11, bajó 9. El algoritmo redistribuyó: O → B pasó de
> 8 a 10 y B → D de 2 a 4, y así recuperó 2. El contador de rutas sigue en 18 porque la ruta queda
> inactiva, no se borra; en la tabla aparece como inactiva.

**Acción 3.** Pulsar «Restablecer red inicial». En «Nueva conexión», elegir origen O, destino T,
capacidad 6, y pulsar «Agregar conexión». Después, «Recalcular flujo».

**Debe verse:** flujo y corte 31; el corte suma la ruta O → T.

**David:**

> Volvemos a la red inicial y agregamos una conexión directa de O a T, con capacidad 6. El flujo
> sube a 31, exactamente 6 más. La nueva ruta va directo del lado S al lado del destino, así que
> pasa por encima del cuello de botella y se llena completa. La partición es la misma y el corte
> tiene una ruta más.

**Acción 4.** «Restablecer red inicial». Elegir la ruta O → B, poner «Nueva capacidad» 12 y
pulsar «Cambiar capacidad». «Recalcular flujo».

**Debe verse:** el flujo sigue en 25.

**David:**

> Ahora cambiamos capacidades. Si ampliamos O → B de 10 a 12, el flujo sigue en 25. Es lógico:
> O → B no está en el corte, así que ampliarla no sirve.

**Acción 5.** «Restablecer red inicial». Elegir C → G, capacidad 8, «Cambiar capacidad» y
«Recalcular flujo». Después repetir con capacidad 12.

**Debe verse:** con 8, el flujo es 27; con 12, sigue en 27 y el corte cambia a D → H, E → H,
G → T, I → T.

**David:**

> En cambio, C → G sí está en el corte. Si la subimos de 6 a 8, el flujo sube a 27. Pero si la
> subimos hasta 12, el flujo se queda en 27: apareció otro cuello de botella, ahora en las rutas
> que llegan a H y a T. Ampliar una ruta del corte ayuda, pero solo hasta que otra ruta pasa a
> ser el límite.

**Acción 6.** En «Nueva conexión», elegir origen A y destino O, y pulsar «Agregar conexión».

**Debe verse:** el mensaje de error que dice que la ruta es recíproca de O → A.

**David:**

> La app también impide modificaciones que el enunciado no permite. Si intento agregar A → O, la
> rechaza porque ya existe O → A. Lo mismo pasa con los lazos y las rutas repetidas, y el
> campo de capacidad solo acepta enteros de 1 a 12.

**Acción 7.** «Restablecer red inicial», «Calcular flujo máximo» y bajar a «Comparación de
configuraciones».

**Debe verse:** Red inicial 25/25; Modificación 1 16/16; Modificación 2 31/31.

**Denys:**

> Esta tabla resume las tres configuraciones que elegimos para el informe: la red inicial, la
> modificación 1, que quita la ruta O → A, y la modificación 2, que agrega O → T con capacidad 6.
> Son las mismas que acabamos de hacer a mano, y los valores coinciden: 25, 16 y 31. En las tres,
> el flujo máximo es igual a la capacidad del corte mínimo. La conclusión es que el cuello de
> botella depende de toda la estructura de la red: quitar una ruta cambió por completo dónde está
> el límite, y agregar una conexión que pasa por encima del corte lo amplió sin moverlo.

### Bloque 6 · Verificación — Denys (12:45–13:45)

**En pantalla:** la sección 5 del informe: la red de comprobación (Figura 5.2) y la salida del
código (Figura 5.3).

**Denys:**

> Para confiar en el código, primero lo probamos con una red pequeña que se puede resolver a
> mano: seis centros y ocho rutas. A mano hicimos las mismas iteraciones del algoritmo: tres
> caminos aumentantes y un flujo de 12. También encontramos un corte de capacidad 12, con S igual
> a O, A y B. Como el flujo y el corte valen lo mismo, ninguno de los dos se puede mejorar, así que
> los dos son óptimos. El código entregó exactamente los mismos caminos, flujos y corte.
>
> Para la red principal y sus dos modificaciones comprobamos tres cosas: que ninguna ruta supera
> su capacidad, que en cada centro intermedio entra lo mismo que sale y que el valor del flujo es
> igual al corte. Además el proyecto tiene 117 pruebas automáticas que fijan estos resultados.

### Bloque 7 · Preguntas sobre el modelo, el algoritmo y el código (13:45–16:00)

**En pantalla:** cada pregunta escrita en pantalla mientras se responde.

**Denys:** «Esta parte responde las preguntas que creemos que nos haría el profesor.»

**Pregunta 1 (modelo) — Denys.** *¿Por qué no se permiten rutas recíprocas?*

> Lo exige el enunciado, pero además tiene una razón práctica. En el grafo residual, cada ruta de
> u a v genera un arco inverso de v a u. Si también existiera una ruta real de v a u, se
> mezclarían dos cosas distintas en el mismo par de centros.

**Pregunta 2 (modelo) — Denys.** *Si O puede despachar 31 paquetes por hora, ¿por qué el máximo es
25?*

> Porque el límite no está en la salida ni en la llegada, sino en el corte de cinco rutas
> intermedias, que suma 25. Por más que salgan 31 de O, no pueden pasar más de 25 por ese corte.

**Pregunta 3 (algoritmo) — Paulo.** *¿Para qué sirven los arcos inversos?*

> Permiten corregir. Si un camino anterior mandó flujo por una ruta que convenía usar de otra
> forma, un camino nuevo puede usar el arco inverso para devolver ese flujo y redirigirlo. Sin
> ellos, el algoritmo podría quedarse en un flujo que no es el máximo.

**Pregunta 4 (algoritmo) — Paulo.** *¿Por qué el resultado de Edmonds–Karp es el máximo y no solo
un flujo válido?*

> Porque termina cuando ya no hay camino de O a T en el residual. En ese momento, los centros que
> se alcanzan desde O definen un corte cuyas rutas están todas saturadas, y su capacidad es igual
> al flujo. Ningún flujo puede superar un corte, así que no existe uno mayor.

**Pregunta 5 (código) — David.** *¿Usaron alguna librería para calcular el flujo?*

> No. El algoritmo, el corte y las comprobaciones son código propio, en la carpeta `src`. Streamlit
> se usa para la interfaz, pyvis para dibujar la red y pandas para las tablas. En el archivo de
> dependencias dejamos anotado que no se debe agregar ninguna librería que calcule flujo o cortes.

**Pregunta 6 (código) — David.** *¿Qué pasa si alguien intenta una modificación inválida?*

> Antes de aplicar cualquier cambio, la red se valida: sin lazos, sin rutas repetidas o
> recíprocas, capacidades enteras de 1 a 12 y centros que existan. Si algo no cumple, la app
> muestra el motivo y la red no cambia. Además, los cambios se hacen sobre una copia en memoria;
> el archivo de la red inicial nunca se modifica.

### Bloque 8 · Cierre — Paulo (16:00–16:30)

**Paulo:**

> En resumen, modelamos la red como un grafo dirigido con capacidades, implementamos Edmonds–Karp
> con código propio, obtuvimos el corte mínimo del mismo resultado y verificamos que coinciden
> en las tres configuraciones. El informe y el código están en el repositorio que aparece en
> pantalla. Gracias por ver el video.

**En pantalla:** https://github.com/sofiarodrigueznog/claude-asi-no-era

## 4. Grabación y entrega

### 4.1 Antes de grabar

- Ensayar una vez con cronómetro. Si da menos de 12 minutos, revisar si se saltó algún bloque.
- Grabar por Meet, Zoom o Teams con la pantalla compartida, así los tres aparecen en la misma
  grabación. Conviene tener la cámara encendida al hablar, porque la participación se evalúa.
- Abrir la app en el navegador con zoom al 125 % o 150 %, para que se lean las etiquetas de las
  rutas, y cerrar notificaciones y pestañas que no se usen.
- Pulsar «Restablecer red inicial» antes de empezar. Revisar que el origen sea O y el destino T.
- Tener abiertos el informe en la Figura 1.1, en la tabla de la sección 2.4 y en la sección 5, y
  `src/flujo.py` en el editor.
- Antes de cada demostración, confirmar que el número que aparece es el de la línea «Debe verse».
  Si no coincide, detener la grabación y restablecer la red.

### 4.2 Al subir el video

- Subirlo a YouTube como **Público**. «No listado» también se abre con el enlace, pero «Público»
  cumple la indicación al pie de la letra.
- Si se usa Google Drive, compartir con «Cualquier persona con el enlace».
- Probar el enlace en una ventana de incógnito, sin sesión iniciada, antes de entregarlo.
- **Un solo integrante** adjunta el enlace en Educa. Los demás no suben nada.
- El aviso no indica la fecha límite del video: hay que confirmarla en Educa.

### 4.3 Errores que conviene evitar

- Decir que el flujo es 25 «porque es lo que sale de O»: salen 31, y el límite está en el corte.
- Llamar «T» al conjunto del corte sin aclarar que es el lado del destino; en la explicación
  conviene decir «el lado del destino» y solo mencionar que la app lo muestra como T.
- Decir que Edmonds–Karp es más rápido en nuestra red: su cota es mayor. La razón de la elección
  es que no depende de las capacidades y que siempre termina.
- Mostrar solo las configuraciones guardadas: la rúbrica pide simulación interactiva.
- Leer el guion palabra por palabra: se nota y resta en la evaluación de la exposición.
