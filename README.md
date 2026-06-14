1. ¿Diferencia entre sistema experto y software tradicional?
El software normal sigue pasos fijos (receta de cocina). El sistema experto no, porque sus reglas son declarativas; el motor decide qué usar dependiendo de lo que el usuario ingrese, lo que lo hace mucho más flexible

2. ¿Por qué separar el conocimiento del motor? ¿Ventaja?
Porque así es más fácil darle mantenimiento. Si quiero cambiar o agregar una regla, no tengo que meterme a tocar el código del motor de inferencia, solo actualizo la base de reglas. Es como separar el manual de instrucciones (conocimiento) del lector (motor)

3. Base de hechos vs. base de conocimiento:
La base de conocimiento es donde viven todas las reglas (lo que el sistema sabe en general). La base de hechos es lo que el usuario responde en el momento (lo que el sistema sabe del problema actual). Una es fija y la otra cambia en cada ejecución

4. ¿Qué es explicar razonamiento? ¿Por qué es importante?
Es que el sistema diga "llegué a esta conclusión porque se activaron estas reglas". En medicina o derecho es vital porque, si el sistema falla, el experto humano necesita saber por qué para corregir o validar la decisión; no puedes solo confiar en una "caja negra

 5. ¿Por qué fracasaron en los 90? (3 razones):

Altos costos de mantenimiento y actualización.

Rigidez ante datos ambiguos o incompletos.

El surgimiento de modelos estadísticos basados en datos (Machine Learning) que no requieren reglas manuales.

6. Regla COVID:Sí se activa. La lógica (True AND False) OR True resulta en True debido a la presencia de perdida_olfato.7. Tabla de verdad (A XOR B) 

7. Tabla de verdad (A XOR B):
----la tabla se encuentra en img---


8. Encadenamiento:
Hacia adelante: Parte de hechos conocidos hacia una conclusión (Diagnóstico).
Hacia atrás: Parte de una meta (hipótesis) hacia los hechos necesarios (Validación).

9. Reglas para asesor de lenguajes:

SI objetivo == "web" ENTONCES "JavaScript"

SI (objetivo == "datos") ENTONCES "Python"

SI (objetivo == "videojuegos") ENTONCES "C++"

10. Red de inferencia:
grap LR
    A[objeto web] -->(JavaScript)
    C[objeto datos] --> D(python)
    E[objetivo juegos] --> F(C++)

11. Conflicto de reglas:
Puede generar ambigüedad. Se resuelve asignando pesos de certeza a las reglas o aplicando el criterio de "especificidad" (dar prioridad a la regla con más condiciones).  