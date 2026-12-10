# Zentheris · Especificación de requerimientos del MVP

Versión 2.3 · Consolidada MVP · 02/12/2026 (America/Bogota). Reemplaza a las versiones 2.0, 2.1 y 2.2 y a «Zentheris - Especificación de Requerimientos vFinal». Correcciones del 10/12/2026: el alcance presenta «estrato 3 en adelante» como propuesta pendiente de fuentes, no como hecho, y las restricciones de diseño pasan de RD-01 a RD-08 a RDS-01 a RDS-08 para no confundirse con los casos de rendimiento (RD) del plan de pruebas; ningún requisito cambia de contenido.

**Alcance:** aplicación móvil para Android e iOS que permite a los hogares consultar y entender su consumo de energía por zonas. En esta versión el consumo es simulado por el sistema. Población objetivo: la propuesta inicial es estrato 3 en adelante, pendiente de sustentar con fuentes sólidas; las MiPyMEs son una visión futura, fuera de esta versión.

---

## Definiciones

| Término | Significado |
|---|---|
| Persona | Alguien que todavía no tiene cuenta en Zentheris o que aún no ha verificado su correo. |
| Usuario | Persona con una cuenta creada y su correo verificado. |
| Miembro | Usuario que pertenece de forma activa a un hogar. Un usuario puede ser miembro de un solo hogar a la vez. |
| Administrador | El único miembro de cada hogar que tiene el rol de administrador. |
| Zona | Espacio del hogar cuyo consumo se mide por separado. Hay 9 zonas posibles: cocina, sala, dormitorio y baño (básicas); oficina y lavandería (complementarias); terraza, garaje y cuarto de servicio (extras). |
| Hora completa | Intervalo de 60 minutos que ya terminó; por ejemplo, de 14:00 a 15:00. La «última hora completa» es la más reciente que ya terminó. |
| Hora recién generada | Hora cuyo consumo el sistema genera después de creado el hogar, al terminar esa hora o al recuperar horas faltantes. No incluye el historial inicial. |
| Consumo simulado | Valor de consumo en kWh que el sistema genera por zona y por hora, sin medidores reales. |
| Historial inicial | Consumo simulado de los 30 días anteriores (720 horas) que el sistema genera al crear el hogar. |
| Promedio histórico de una hora | Promedio del consumo registrado en esa misma hora del día durante los 30 días completos anteriores, sin contar las horas sin dato. |
| Estado de consumo | Clasificación de un valor frente a su referencia: normal, elevado o crítico, según los umbrales de la tabla A1 del Anexo A. |
| Participación de una zona | Porcentaje que representa el consumo de una zona dentro del consumo total del hogar en la misma hora. |
| Tarifa vigente | Tarifa del hogar que no ha sido reemplazada por otra. Su mes de inicio nunca es posterior al mes actual. |
| Meta activa | Meta mensual de consumo, en kWh, que el hogar tiene en uso. Un hogar tiene como máximo una. |

## Actores

| Actor | Quién es | Cómo accede | Qué puede hacer | Qué no puede hacer |
|---|---|---|---|---|
| Persona | Alguien sin cuenta o con el correo sin verificar. | Abre la aplicación sin sesión. | Crear una cuenta, verificar su correo y pedir el restablecimiento de su contraseña. | Ver o modificar datos de cualquier hogar o usuario. |
| Usuario | Cualquier persona con cuenta verificada, sea cual sea su situación frente a un hogar. | Inicia sesión con correo y contraseña. | Iniciar y cerrar sesión, y restablecer su contraseña. | Acceder a datos sin una sesión válida. |
| Usuario sin hogar | Usuario que no es miembro de ningún hogar. | Inicia sesión y llega al Onboarding o a Invitación recibida. | Crear un hogar, aceptar o rechazar una invitación dirigida a su correo y cerrar sesión. | Ver consumo, alertas, consejos ni configuración de un hogar. |
| Miembro | Usuario que pertenece a un hogar con el rol de miembro. | Inicia sesión y llega al Panel principal. | Ver Panel, Zonas e Historial según los permisos del hogar; ver y leer sus alertas si tiene el permiso; seguir sus consejos; cambiar sus interruptores y su base de comparación; editar su perfil, correo y contraseña; ver miembros, permisos, tarifa y Fuentes de datos; cambiar la meta si tiene el permiso; salir del hogar y eliminar su cuenta. | Invitar, expulsar, transferir la administración, cancelar invitaciones, cambiar permisos o tarifa, editar zonas o ingresar consumo. |
| Administrador | El único miembro de cada hogar con el rol de administrador. | Inicia sesión y llega al Panel principal. | Todo lo que puede un miembro, sin depender de los permisos del hogar, más invitar, expulsar, transferir la administración, cancelar invitaciones, cambiar los permisos, configurar la tarifa y la meta. | Salir del hogar o eliminar su cuenta sin transferir antes la administración si hay otros miembros; editar zonas o ingresar consumo. |
| Sistema | Los procesos automáticos de Zentheris. | Actúa al crear el hogar, al terminar cada hora y antes de responder cada consulta de un hogar. | Generar y recuperar el consumo simulado, calcular estados, crear y entregar alertas y consejos, y aplicar las validaciones. | Crear alertas o consejos sobre el historial inicial, ni cambiar los datos que el usuario ingresó. |

Las tablas de umbrales y fórmulas que usan los requisitos están en el **Anexo A**, al final del documento, y las reglas de presentación en la sección **3. Restricciones de diseño**.

En la columna **Actor** de las tablas, «Miembro, Administrador» indica que el requisito aplica a ambos roles, y «Todos» que aplica a cualquier actor que use la aplicación.

## Módulos

| N.º | Módulo | Cantidad | Códigos |
|---|---|---|---|
| 1 | Registro y verificación de la cuenta | 4 | RF-001 a RF-004 |
| 2 | Inicio y cierre de sesión | 5 | RF-005 a RF-009 |
| 3 | Recuperación y cambio de contraseña | 4 | RF-010 a RF-013 |
| 4 | Perfil y correo | 5 | RF-014 a RF-018 |
| 5 | Eliminación de la cuenta | 3 | RF-019 a RF-021 |
| 6 | Creación del hogar (Onboarding) | 9 | RF-022 a RF-030 |
| 7 | Generación del consumo simulado | 3 | RF-031 a RF-033 |
| 8 | Panel principal | 9 | RF-034 a RF-042 |
| 9 | Zonas | 3 | RF-043 a RF-045 |
| 10 | Historial | 7 | RF-046 a RF-052 |
| 11 | Alertas | 8 | RF-053 a RF-060 |
| 12 | Consejos | 6 | RF-061 a RF-066 |
| 13 | Notificaciones y preferencias | 2 | RF-067 a RF-068 |
| 14 | Meta de consumo | 4 | RF-069 a RF-072 |
| 15 | Tarifa | 5 | RF-073 a RF-077 |
| 16 | Fuentes de datos | 3 | RF-078 a RF-080 |
| 17 | Miembros e invitaciones | 12 | RF-081 a RF-092 |
| 18 | Permisos del hogar | 4 | RF-093 a RF-096 |
| | **Total de requisitos funcionales** | **96** | |
| 19 | Plataforma y rendimiento (no funcional) | 3 | RNF-01 a RNF-03 |
| 20 | Seguridad y privacidad (no funcional) | 6 | RNF-04 a RNF-09 |
| 21 | Integridad y conservación de los datos (no funcional) | 5 | RNF-10 a RNF-14 |
| 22 | Presentación y usabilidad (no funcional) | 4 | RNF-15 a RNF-18 |
| 23 | Mantenibilidad y evolución (no funcional) | 4 | RNF-19 a RNF-22 |
| | **Total de requisitos no funcionales** | **22** | |
| 24 | Restricciones de diseño | 8 | RDS-01 a RDS-08 |
| | **Anexo A · Parámetros de cálculo** | 6 tablas | A1 a A6 |

---

## 1. Requisitos funcionales

### 1.1 Registro y verificación de la cuenta

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-001 | Crear cuenta | Persona | Cuando una persona envía el registro con nombre completo, correo, contraseña y confirmación válidos (el celular es opcional), el sistema debe crear la cuenta, enviar un enlace de verificación a ese correo y mostrar «Revisa tu correo». Si el correo ya pertenece a una cuenta, no debe crear otra y debe mostrar el mismo mensaje, sin revelar que ya existía. |
| RF-002 | Validar la contraseña del registro | Persona | Mientras la persona escribe, el sistema debe indicar si se cumple cada requisito de la contraseña: mínimo 8 caracteres, al menos una mayúscula y al menos un número. Si falta alguno o la confirmación no coincide, debe impedir el envío, mantener visibles los requisitos que faltan y avisar que las contraseñas no coinciden. |
| RF-003 | Verificar el correo | Persona | Cuando una persona abre un enlace de verificación vigente, el sistema debe marcar su correo como verificado y permitirle iniciar sesión. Si el enlace venció, debe informarlo y no verificar el correo. |
| RF-004 | Crear la ficha en el primer acceso | Sistema | Cuando un usuario inicia sesión por primera vez, el sistema debe crear su ficha de perfil con el nombre y el teléfono del registro, y sus preferencias con los valores por defecto. |

### 1.2 Inicio y cierre de sesión

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-005 | Iniciar sesión | Usuario | Cuando un usuario ingresa su correo y su contraseña correctos, el sistema debe iniciar su sesión. Si alguno de los dos es incorrecto, no debe iniciarla y debe mostrar un mensaje que no indique cuál dato falló. |
| RF-006 | Correo sin verificar | Persona | Si una persona intenta iniciar sesión con una cuenta cuyo correo no está verificado, el sistema no debe iniciar la sesión y debe indicarle que primero verifique su correo. |
| RF-007 | Destino después de iniciar sesión | Sistema | Al iniciar sesión, el sistema debe llevar al miembro de un hogar al Panel principal; al usuario sin hogar con una invitación pendiente, a Invitación recibida; y al usuario sin hogar ni invitaciones, al Onboarding. |
| RF-008 | Cerrar sesión desde Configuración | Miembro, Administrador | Cuando un miembro elige «Cerrar sesión» en Configuración, el sistema debe cerrar su sesión en ese dispositivo y mostrar la pantalla de inicio. |
| RF-009 | Cerrar sesión durante el Onboarding | Usuario sin hogar | Cuando un usuario elige «Cerrar sesión» en el Onboarding o en Invitación recibida, el sistema debe pedir confirmación. Al confirmar, debe descartar los datos del hogar ingresados, conservar la cuenta y, en el siguiente inicio de sesión, empezar el Onboarding desde el primer paso. |

### 1.3 Recuperación y cambio de contraseña

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-010 | Solicitar recuperación de contraseña | Persona | Cuando una persona escribe un correo en «¿Olvidaste tu contraseña?», el sistema debe enviar un enlace de restablecimiento si el correo pertenece a una cuenta y mostrar el mismo mensaje de confirmación en ambos casos. |
| RF-011 | Restablecer la contraseña | Usuario | Cuando un usuario abre un enlace de restablecimiento vigente y define una contraseña que cumple los tres requisitos, el sistema debe reemplazar su contraseña. Si el enlace venció, debe informarlo y no cambiarla. |
| RF-012 | Verificar la contraseña actual | Miembro, Administrador | Cuando un miembro escribe su contraseña actual en Cambiar contraseña, el sistema debe comprobarla y habilitar los campos de la contraseña nueva solo si es correcta. Si no lo es, debe mostrar un error y mantenerlos deshabilitados. |
| RF-013 | Cambiar la contraseña | Miembro, Administrador | Cuando un miembro con la contraseña actual verificada guarda una nueva que cumple los tres requisitos, el sistema debe reemplazarla. Si la nueva es igual a la actual, debe rechazar el cambio y pedir una distinta. |

### 1.4 Perfil y correo

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-014 | Editar nombre y teléfono | Miembro, Administrador | Cuando un miembro guarda Editar perfil, el sistema debe actualizar su nombre completo y su teléfono. El nombre es obligatorio: si queda vacío, debe impedir el guardado. El teléfono es opcional y puede dejarse vacío. |
| RF-015 | Subir foto de perfil | Miembro, Administrador | Cuando un miembro sube una imagen JPG, PNG o WebP de máximo 2 MB, el sistema debe guardarla como su foto de perfil. Si tiene otro formato o pesa más, debe rechazarla, mostrar el motivo y conservar la foto anterior. |
| RF-016 | Eliminar foto de perfil | Miembro, Administrador | Cuando un miembro elimina su foto, el sistema debe borrarla. Mientras no tenga foto, el sistema debe mostrar un avatar con sus iniciales. |
| RF-017 | Solicitar cambio de correo | Miembro, Administrador | En Gestionar correo, el sistema debe mostrar el correo actual sin permitir editarlo en ese campo. Cuando el miembro escribe y confirma un correo nuevo, debe enviar un enlace de confirmación a ese correo y mantener el actual hasta que se confirme. |
| RF-018 | Confirmar el cambio de correo | Miembro, Administrador | Cuando un miembro abre el enlace de confirmación vigente enviado a su correo nuevo, el sistema debe reemplazar su correo por el nuevo. |

### 1.5 Eliminación de la cuenta

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-019 | Eliminar la cuenta | Miembro, Administrador | Cuando un miembro elige «Eliminar cuenta», el sistema debe pedir una confirmación que advierta que no se puede deshacer. Al confirmar, debe borrar su cuenta, nombre, teléfono, foto, preferencias y su registro de alertas leídas y consejos completados, terminar su membresía y cerrar su sesión. |
| RF-020 | Conservar los registros del hogar | Sistema | Cuando se elimina la cuenta de un miembro de un hogar que conserva otros miembros, el sistema debe conservar el consumo, las zonas, las tarifas, las metas, las alertas y los consejos del hogar, y dejar sus membresías anteriores y las invitaciones que envió sin ningún vínculo con esa persona. |
| RF-021 | Eliminación de la cuenta del administrador | Administrador | Si el administrador intenta eliminar su cuenta y hay otros miembros activos, el sistema debe impedirlo sin cambiar nada e indicarle que primero transfiera la administración. Si es el único miembro, al confirmar debe eliminar también el hogar y todos sus datos. |

### 1.6 Creación del hogar (Onboarding)

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-022 | Datos básicos del hogar | Usuario sin hogar | En el primer paso, el sistema debe pedir el nombre del hogar y el tipo de vivienda (apartamento, casa, apartaestudio, dúplex o casa campestre), y no debe permitir pasar a las zonas si falta alguno de los dos. |
| RF-023 | Zonas de un apartaestudio | Usuario sin hogar | Para un apartaestudio, el sistema debe mostrar solo cocina, sala, dormitorio, baño, oficina y lavandería; bloquear las demás al llegar a 5 zonas e impedir continuar con menos de 3 zonas básicas, explicando el motivo de cada bloqueo. |
| RF-024 | Zonas de los demás tipos de vivienda | Usuario sin hogar | Para apartamento, casa, dúplex o casa campestre, el sistema debe mostrar las 9 zonas, con cocina, sala, dormitorio y baño ya seleccionadas y sin posibilidad de quitarlas, explicando el motivo si el usuario lo intenta. |
| RF-025 | Ajustar las zonas al cambiar el tipo | Usuario sin hogar | Cuando el usuario cambia el tipo de vivienda con zonas ya elegidas, el sistema debe quitar las que el nuevo tipo no permite, agregar las obligatorias y mostrar un aviso del ajuste. |
| RF-026 | Crear el hogar | Usuario sin hogar | Cuando el usuario confirma el Onboarding, el sistema debe mostrar una pantalla de carga y crear el hogar con ese usuario como administrador, las zonas elegidas y los permisos por defecto. Si cualquier parte falla, no debe guardar nada del hogar y debe mostrar un error con «Reintentar». |
| RF-027 | Generar el historial inicial | Sistema | Al crear un hogar, el sistema debe generar el consumo simulado de cada zona para las 720 horas completas de los 30 días anteriores. |
| RF-028 | Validar la creación del hogar | Sistema | El sistema debe rechazar, sin crear nada, la creación de un hogar cuyas zonas no cumplan las restricciones de su tipo de vivienda, aunque la solicitud no venga del Onboarding, y la de un usuario que ya es miembro de otro hogar. |
| RF-029 | Zonas fijas | Sistema | El sistema no debe permitir agregar, renombrar ni eliminar zonas después de crear el hogar. |
| RF-030 | Asignar el perfil de consumo | Sistema | Al crear un hogar, el sistema debe asignarle uno de 5 perfiles de consumo (compacto, eficiente, intermedio, familiar o amplio): el mismo tipo de vivienda y las mismas zonas dan siempre el mismo perfil. Si ese perfil no existe o está inactivo, asigna «Consumo eficiente». El perfil no cambia ni se muestra a los miembros. |

### 1.7 Generación del consumo simulado

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-031 | Generar el consumo de cada hora | Sistema | Al terminar cada hora, el sistema debe generar un valor de consumo simulado en kWh para cada zona que el hogar eligió en el Onboarding, y para ninguna otra. |
| RF-032 | Recuperar las horas faltantes | Sistema | Antes de responder cualquier consulta de consumo, alertas o consejos de un hogar, el sistema debe generar todas las horas completas que falten desde la última registrada, sin guardar nunca dos valores para la misma zona y hora. |
| RF-033 | Sin ingreso manual de consumo | Sistema | El sistema no debe permitir a ningún usuario ingresar ni modificar valores de consumo. |

### 1.8 Panel principal

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-034 | Saludo según la hora | Miembro, Administrador | El sistema debe saludar al miembro por su primer nombre con «Buenos días» de 5:00 a 11:59, «Buenas tardes» de 12:00 a 18:59 y «Buenas noches» de 19:00 a 4:59, en hora de Colombia. |
| RF-035 | Campana de alertas | Miembro, Administrador | El sistema debe mostrar la campana de alertas al administrador y a los miembros con el permiso de recibir alertas, con un indicador mientras tengan alertas sin leer. |
| RF-036 | Mostrar el consumo actual | Miembro, Administrador | El sistema debe mostrar la potencia promedio del hogar en la última hora completa, en kW, con el intervalo de esa hora (por ejemplo, «14:00–15:00») y la diferencia porcentual frente a la hora anterior. |
| RF-037 | Estado del consumo actual | Sistema | El sistema debe clasificar el consumo actual como normal, elevado o crítico frente a su referencia (promedio histórico de esa hora o, si el miembro compara con la meta y hay meta activa, la meta), con los umbrales de la tabla A1. Con menos de 7 días con dato, debe mostrar «Sin referencia suficiente». |
| RF-038 | Mostrar el acumulado de hoy | Miembro, Administrador | El sistema debe mostrar el consumo del hogar en kWh desde las 00:00 de hoy hasta el final de la última hora completa. |
| RF-039 | Estado del acumulado de hoy | Sistema | El sistema debe clasificar el acumulado de hoy como normal, elevado o crítico frente al promedio acumulado a esa hora o, si el miembro compara con la meta y hay meta activa, frente al límite diario, con los umbrales de la tabla A1. Con meta, debe mostrar el límite con el texto «Límite». |
| RF-040 | Zonas en el Panel | Miembro, Administrador | El sistema debe listar las zonas en orden alfabético con su participación en la última hora completa y su estado, en vista larga o compacta según elija el miembro. |
| RF-041 | Estado de la participación de una zona | Sistema | El sistema debe clasificar la participación de cada zona como normal, elevado o crítico frente a su participación habitual a esa hora, con los umbrales de la tabla A1. |
| RF-042 | Selector kW/COP | Miembro, Administrador | Cuando el miembro elige kW o COP, el sistema debe mostrar todas las cards en esa unidad. Sin tarifa vigente, no debe ofrecer COP y las cards de costo deben invitar a configurar la tarifa. |

### 1.9 Zonas

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-043 | Listar las zonas | Miembro, Administrador | En Zonas, el sistema debe mostrar todas las zonas en orden alfabético, cada una con ícono, nombre, consumo de la última hora completa en kW y estado de participación, y abrir la pantalla de la zona cuando el miembro la toca. |
| RF-044 | Pantalla de una zona | Miembro, Administrador | El sistema debe mostrar el consumo de la zona en la última hora completa en kW con un gráfico, su estado de consumo y su participación con su estado, sin ninguna opción para editar la zona. |
| RF-045 | Estado de consumo de la zona | Sistema | El sistema debe clasificar el consumo de cada zona como normal, elevado o crítico frente a su promedio histórico en esa hora, nunca frente a la meta, con los umbrales de la tabla A1. |

### 1.10 Historial

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-046 | Consultar un periodo | Miembro, Administrador | Cuando el miembro elige Día (desde las 00:00 de hoy), Semana (desde el lunes) o Mes (desde el día 1), el sistema debe actualizar todas las cards y mostrar el total en kWh hasta el final de la última hora completa. |
| RF-047 | Comparar con el periodo anterior | Sistema | El sistema debe comparar el total con el mismo tramo del periodo anterior (tabla A2) y clasificar la diferencia como menor, similar, mayor o muy mayor (tabla A3). Si ese tramo no tiene consumo en todas sus horas, debe mostrar «No hay datos». |
| RF-048 | Gráfico de consumo | Miembro, Administrador | El sistema debe mostrar el consumo del periodo en barras o línea, según elija el miembro, para el hogar completo (General) o para la zona elegida en el filtro. |
| RF-049 | Gráfico de anillo | Miembro, Administrador | Con el filtro General, el sistema debe ofrecer un anillo con la participación de cada zona. Si hay más de 4 zonas, muestra las 4 mayores y agrupa el resto en «Otras zonas»; la lista junto al anillo muestra todas con su porcentaje. |
| RF-050 | Picos del periodo | Miembro, Administrador | El sistema debe identificar los picos del periodo según la tabla A4, marcar en el gráfico el más alto con la etiqueta «Pico» y mostrar en una card el más reciente con su estado escrito en texto. Si no hubo picos, la card debe decir «Sin picos en este periodo». |
| RF-051 | Costo del periodo | Miembro, Administrador | Si el hogar tiene tarifa, el sistema debe mostrar el costo del periodo en COP con la tarifa vigente en cada fecha, y sumar el cargo fijo mensual solo en la vista Mes. |
| RF-052 | Proyección al cierre | Miembro, Administrador | El sistema debe mostrar la proyección del consumo y del costo al cierre del periodo, calculada con la fórmula de la tabla A5. |

### 1.11 Alertas

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-053 | Alertas de consumo por zona | Sistema | Cuando, en una hora recién generada, una zona queda en estado elevado o crítico, el sistema debe crear una alerta de esa zona con severidad de advertencia o crítica, respectivamente. Nunca por el historial inicial, y como máximo una por tipo, zona y día. |
| RF-054 | Alerta de cierre de mes | Sistema | En la primera generación de consumo después de las 00:00 del día 1, el sistema debe crear la alerta de cierre del mes anterior frente a la referencia de la tabla A6: informativa si el consumo quedó igual o por debajo y de advertencia si la superó. No la crea si no hay referencia ni para meses que terminaron antes de la creación del hogar. |
| RF-055 | Avisos de nuevo miembro y nuevo consejo | Sistema | Cuando un usuario se une al hogar, el sistema debe crear una alerta informativa «[Nombre] se unió al hogar» para los demás miembros. Cuando crea un consejo, debe crear una alerta informativa que avise de la recomendación nueva. |
| RF-056 | Entrega de alertas | Sistema | El sistema debe entregar cada alerta al administrador y a los miembros con el permiso de recibir alertas en el momento de crearla, salvo a quien tenga apagado el interruptor Alertas (alertas de consumo e informativas) o Consejos (avisos de nuevo consejo). |
| RF-057 | Listar las alertas | Miembro, Administrador | En Alertas, el sistema debe mostrar las alertas entregadas al miembro de la más reciente a la más antigua, cada una con su tiempo relativo, si está leída o no y su severidad (crítica, advertencia o informativa). Si no tiene ninguna, debe mostrar un estado vacío. |
| RF-058 | Filtrar las alertas | Miembro, Administrador | Cuando el miembro elige Todas, Consumos, Consejos o Información, el sistema debe mostrar solo las alertas de esa categoría. |
| RF-059 | Marcar como leídas al entrar | Miembro, Administrador | Al abrir Alertas, el sistema debe marcar como leídas solo las alertas no leídas que se muestran en ese momento con el filtro elegido, sin cambiar su estado para los demás miembros. |
| RF-060 | Ocultar las alertas leídas | Sistema | El sistema debe dejar de mostrar a cada miembro una alerta 7 días después de que la leyó, sin borrarla. Las alertas no leídas nunca se ocultan. |

### 1.12 Consejos

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-061 | Consejos por zona | Sistema | Cuando, en una hora recién generada, una zona queda en estado elevado o crítico, el sistema debe crear un consejo de ahorro para esa zona con prioridad media o alta, respectivamente. Nunca por el historial inicial. |
| RF-062 | Consejo por cierre de mes alto | Sistema | Cuando el consumo de un mes supera la referencia de su cierre (tabla A6), el sistema debe crear un consejo general con prioridad baja. |
| RF-063 | Vigencia y variación de los consejos | Sistema | Cada consejo pendiente se muestra 7 días desde su creación y no se crea otro de la misma causa y zona mientras esté vigente. El nuevo usa la variante de texto, de las 2 disponibles, que no usó el anterior de esa causa y zona. Un consejo completado se oculta 7 días después, sin borrarse. |
| RF-064 | Destinatarios del consejo | Sistema | Al crear un consejo, el sistema debe asignarlo a todos los miembros activos del hogar en ese momento; quien se une después no recibe los anteriores. |
| RF-065 | Listar los consejos | Miembro, Administrador | El sistema debe mostrar los pendientes de mayor a menor prioridad y al final los completados con menor opacidad. Sin pendientes, debe mostrar la card «Todo bajo control» encima de los completados visibles. |
| RF-066 | Completar o desmarcar un consejo | Miembro, Administrador | Cuando un miembro marca un consejo, el sistema debe pasarlo a completado y, si lo desmarca, de nuevo a pendiente, en ambos casos solo para ese miembro. |

### 1.13 Notificaciones y preferencias

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-067 | Interruptores de avisos | Miembro, Administrador | Cuando un miembro cambia los interruptores Alertas o Consejos en Configuración, el sistema debe guardar su elección solo para ese miembro. |
| RF-068 | Base de comparación | Miembro, Administrador | Con el interruptor Meta de consumo encendido, el sistema debe comparar las cards del miembro con la meta del hogar; apagado (valor por defecto) o sin meta activa, con el promedio histórico. |

### 1.14 Meta de consumo

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-069 | Establecer la meta mensual | Miembro, Administrador | Cuando el administrador, o un miembro con permiso de modificar metas, guarda una meta mensual en kWh mayor que 0 con su tipo (ahorro, eficiencia o presupuesto), el sistema debe dejarla activa desde ese día. Si está vacía o es menor o igual a 0, debe rechazarla y mostrar el motivo. |
| RF-070 | Referencias al fijar la meta | Miembro, Administrador | En Establecer meta, el sistema debe mostrar el equivalente por día de la meta escrita (meta ÷ días del mes) y, como referencia, el consumo diario promedio de los últimos 30 días. |
| RF-071 | Reemplazar la meta anterior | Sistema | Cuando se guarda una meta nueva, el sistema debe dejar la anterior como inactiva y conservarla sin mostrarla. |
| RF-072 | Meta en solo lectura | Miembro | Si un miembro no es administrador ni tiene el permiso de modificar metas, el sistema debe mostrarle la meta sin permitir cambiarla. |

### 1.15 Tarifa

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-073 | Registrar una tarifa | Administrador | Cuando el administrador guarda un valor por kWh mayor o igual a 0 y un mes de inicio válido, el sistema debe crear la tarifa desde el día 1 de ese mes. El operador es opcional (Afinia, Air-e, CHEC, Celsia, Enel Colombia, EPM, ESSA u Otro operador) y el cargo fijo mensual también, mayor o igual a 0 si se ingresa. |
| RF-074 | Validar el mes de inicio | Administrador | El sistema debe aceptar solo un mes no posterior al actual y, si hay tarifa vigente, posterior al inicio de esa tarifa. Si es futuro, o igual o anterior al de la vigente, debe rechazar la tarifa sin guardar nada, mostrar el motivo y, en el segundo caso, indicar desde qué fecha rige la vigente. |
| RF-075 | Reemplazar la tarifa anterior | Sistema | Cuando se guarda una tarifa nueva, el sistema debe terminar la anterior el día antes del inicio de la nueva y conservarla. |
| RF-076 | Advertir sobre la estimación | Administrador | En Configurar tarifa, el sistema debe advertir que la estimación puede no incluir subsidios, contribuciones u otros cobros. |
| RF-077 | Tarifa en solo lectura | Miembro | Si un miembro no es administrador, el sistema debe mostrarle la tarifa sin permitir cambiarla. |

### 1.16 Fuentes de datos

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-078 | Listar las fuentes de datos | Miembro, Administrador | El sistema debe mostrar la fuente principal y un sensor por zona, cada sensor con su consumo de la última hora completa en kW y su estado, sin permitir agregar, conectar, editar ni eliminar fuentes. |
| RF-079 | Consumo y estado de las fuentes | Sistema | La fuente principal debe mostrar la suma de sus sensores activos, o ningún valor si a alguno le falta el consumo de la última hora completa. Cada sensor es «Pausado» si está pausado; si no, «Sin datos» si le falta ese consumo; y en otro caso, «Activo». |
| RF-080 | Fuentes de datos sin permiso | Miembro | Si un miembro no tiene el permiso de ver el consumo actual, el sistema debe mostrarle los nombres y estados de las fuentes, sin los valores en kW. |

### 1.17 Miembros e invitaciones

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-081 | Listar los miembros | Miembro, Administrador | En Administrar miembros, el sistema debe mostrar el número de miembros activos y el nombre, rol y estado de cada uno. Las invitaciones pendientes solo las ve el administrador. |
| RF-082 | Invitar a un miembro | Administrador | Cuando el administrador envía una invitación a un correo, el sistema debe enviarle un enlace válido por 7 días. Si el correo no se puede enviar, no debe guardar la invitación y debe mostrar un error. |
| RF-083 | Validar la invitación | Administrador | El sistema debe rechazar la invitación, sin enviar correo y mostrando el motivo, si el correo ya es miembro activo del hogar, ya tiene una invitación pendiente en él, si activos más pendientes ya suman 5, o si el hogar ya creó 20 invitaciones ese día, contando las canceladas. |
| RF-084 | Ver una invitación recibida | Usuario sin hogar | Cuando un usuario sin hogar tiene una invitación pendiente, el sistema debe mostrarle en Invitación recibida el nombre del hogar y las opciones Aceptar y Rechazar. |
| RF-085 | Aceptar una invitación | Usuario sin hogar | Cuando el usuario acepta una invitación vigente dirigida a su correo, el sistema debe hacerlo miembro con el rol de miembro y mostrarle el Panel principal. Debe rechazarla, mostrando el motivo, si el correo no coincide, si ya es miembro de otro hogar, si el hogar tiene 5 miembros activos o si está vencida, cancelada, rechazada o ya aceptada. |
| RF-086 | Rechazar una invitación | Usuario sin hogar | Cuando el usuario rechaza una invitación, el sistema debe marcarla como rechazada. |
| RF-087 | Cancelar una invitación | Administrador | Cuando el administrador confirma la cancelación de una invitación pendiente, el sistema debe marcarla como cancelada y su enlace debe dejar de servir. |
| RF-088 | Expulsar a un miembro | Administrador | Cuando el administrador confirma la expulsión de un miembro, el sistema debe terminar la membresía de esa persona. |
| RF-089 | Transferir la administración | Administrador | Cuando el administrador confirma la transferencia a otro miembro activo, el sistema debe darle el rol de administrador, sin pedirle aceptación, y dejar al anterior como miembro. |
| RF-090 | Salir del hogar | Miembro | Cuando un miembro que no es administrador confirma que quiere salir, el sistema debe terminar su membresía y registrar la fecha de salida. |
| RF-091 | Impedir que el administrador salga | Administrador | Si el administrador intenta salir del hogar, el sistema debe impedirlo e indicarle que primero transfiera la administración o, si es el único miembro, que elimine su cuenta. |
| RF-092 | Acciones exclusivas del administrador | Miembro | El sistema no debe mostrar a los miembros que no son administradores las opciones de invitar, expulsar, transferir la administración ni cancelar invitaciones. |

### 1.18 Permisos del hogar

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RF-093 | Cambiar los permisos del hogar | Administrador | Cuando el administrador activa o desactiva un permiso (ver consumo actual, ver historial, recibir alertas o modificar metas), el sistema debe aplicarlo a todos los miembros. Al crear el hogar, los tres primeros quedan activos y el de modificar metas desactivado. |
| RF-094 | Permisos en solo lectura | Miembro | El sistema debe mostrar los permisos a los miembros que no son administradores sin permitirles cambiarlos. |
| RF-095 | Efecto de no tener un permiso | Miembro | Sin ver consumo actual, las cards de datos del Panel, de Zonas y de cada zona se reemplazan por un mensaje de falta de permiso, con el encabezado y el saludo visibles. Sin ver historial, pasa lo mismo con las cards de Historial. Sin recibir alertas, no se muestran la campana ni la pantalla Alertas. |
| RF-096 | Acceso total del administrador | Administrador | El sistema debe dar al administrador acceso a todas las pantallas y acciones, sin importar cómo estén los permisos del hogar. |

---

## 2. Requisitos no funcionales

### 2.1 Plataforma y rendimiento

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RNF-01 | Plataformas móviles | Todos | El sistema debe poder instalarse y usarse como aplicación móvil en teléfonos Android e iOS. |
| RNF-02 | Tiempos de respuesta | Todos | Con 4G y el servidor activo, Panel principal, Zonas, Historial, Alertas y Consejos deben mostrar sus datos en 3 segundos o menos, y la creación de un hogar de 9 zonas con su historial inicial debe terminar en 10 segundos o menos, ambos en al menos el 95 % de los casos. Mientras espera, la aplicación debe mostrar un indicador de carga. |
| RNF-03 | Respuesta después de una suspensión | Sistema | Si el servidor estuvo suspendido, la primera consulta de consumo de un hogar debe responder con todas las horas completas hasta la última, sin huecos ni valores repetidos. |

### 2.2 Seguridad y privacidad

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RNF-04 | Comunicación cifrada | Sistema | Toda la comunicación entre la aplicación y el servidor debe viajar cifrada con HTTPS sobre TLS 1.2 o superior. |
| RNF-05 | Contraseñas protegidas | Sistema | El sistema debe guardar las contraseñas solo como un hash criptográfico unidireccional con sal, generado por el servicio de autenticación, nunca en un formato legible. |
| RNF-06 | Sesión y aislamiento | Sistema | El sistema debe rechazar toda consulta o cambio que no venga de una sesión válida, y un usuario no debe poder leer ni modificar datos de un hogar del que no es miembro activo, aunque conozca su identificador. |
| RNF-07 | Permisos y enlaces validados en el servidor | Sistema | El sistema debe rechazar toda acción para la que el miembro no tiene rol o permiso, aunque no venga de la aplicación, y ningún enlace de invitación aceptado, rechazado, cancelado o vencido debe permitir unirse a un hogar. |
| RNF-08 | No revelar la existencia de cuentas | Sistema | El registro, la recuperación de contraseña y las invitaciones no deben revelar si un correo pertenece a una cuenta o a otro hogar. Única excepción: al invitar, el administrador sabe si el correo ya es miembro activo de su hogar o ya tiene una invitación pendiente en él. |
| RNF-09 | Datos personales | Sistema | El sistema solo debe pedir como datos personales nombre, correo, teléfono (opcional) y foto (opcional), y el nombre y la foto solo deben verlos el titular y los miembros activos de su hogar. |

### 2.3 Integridad y conservación de los datos

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RNF-10 | Operaciones completas o nulas | Sistema | La creación del hogar, la transferencia de la administración, la creación de una invitación y la eliminación de la cuenta deben completarse enteras o no dejar ningún cambio. |
| RNF-11 | Unicidad bajo uso simultáneo | Sistema | Aunque lleguen solicitudes al mismo tiempo, no puede haber un usuario activo en dos hogares, un hogar con más de una meta activa o más de una tarifa abierta, ni dos valores de consumo para la misma zona y hora. |
| RNF-12 | Conservación e historial | Sistema | El consumo, las alertas y los consejos no se borran al ocultarse. Las tarifas y metas anteriores se conservan con sus fechas de inicio y fin para saber cuál regía en cada fecha; si una meta se reemplaza el mismo día en que empezó, la anterior queda inactiva sin fecha de fin y ese día rige la más reciente. |
| RNF-13 | Simulación reproducible | Sistema | Con el mismo hogar, zona, hora y versión del modelo, el sistema debe generar siempre el mismo valor de consumo simulado. |
| RNF-14 | Procedencia del dato | Sistema | El sistema debe distinguir el consumo simulado del real, y la ausencia de dato de un consumo igual a cero. |

### 2.4 Presentación y usabilidad

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RNF-15 | Idioma y lenguaje | Todos | Todos los textos visibles deben estar en español de Colombia y sin términos técnicos como códigos de error, nombres internos de datos o términos de programación. |
| RNF-16 | Hora de Colombia | Todos | Todas las fechas, horas, días y meses deben calcularse y mostrarse en la hora de Colombia (UTC−5). |
| RNF-17 | Estados accesibles | Todos | Cada estado de consumo debe mostrarse con su palabra (Normal, Elevado o Crítico) y su ícono, además del color. El texto debe tener un contraste mínimo de 4,5:1 con su fondo, y de 3:1 si es texto grande o un ícono de estado. |
| RNF-18 | Adaptación a pantallas | Todos | Todas las pantallas deben verse completas, sin texto cortado ni elementos superpuestos, en teléfonos Android e iOS desde 360 px de ancho. |

### 2.5 Mantenibilidad y evolución

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RNF-19 | Parámetros configurables | Sistema | Los umbrales de estado, las reglas de alertas y consejos y los textos visibles deben poder cambiarse o ampliarse sin modificar la estructura de la base de datos; los umbrales, además, sin cambiar la aplicación móvil, y los textos sin cambiar la lógica. |
| RNF-20 | Organización por módulos | Sistema | El código debe organizarse en módulos por funcionalidad (cuenta, hogar, consumo, alertas, consejos y configuración), de modo que cambiar uno no obligue a modificar los demás. |
| RNF-21 | Interfaz documentada | Sistema | Todas las operaciones entre la aplicación y el servidor deben estar descritas en una especificación documentada que se valide sin errores antes de cada entrega. |
| RNF-22 | Preparación para medidores reales | Sistema | Debe ser posible reemplazar el consumo simulado por datos de medidores reales sin cambiar las pantallas de la aplicación. |

---

## 3. Restricciones de diseño

Reglas de presentación que la interfaz debe cumplir en todas las pantallas.

| ID | Nombre | Actor | Descripción |
|---|---|---|---|
| RDS-01 | Formato numérico | Todos | Los números deben llevar coma decimal y punto de miles («2,40 kW», «$14.400»): kW con 2 decimales, kWh con 1 y COP sin decimales. Los porcentajes llevan un espacio sin ruptura antes de «%» («34 %»). |
| RDS-02 | Abreviatura de miles en COP | Todos | En cards y ejes, el COP desde 1.000 se abrevia con «k» minúscula y 1 decimal que se omite si es cero, también sobre un millón (6.500 → «$6,5k», 6.000 → «$6k», 1.250.000 → «$1.250k»). Por debajo de 1.000 no se abrevia. |
| RDS-03 | Números negativos | Todos | Los negativos llevan un guion delante y, cuando el valor queda justo en la mitad, se redondean alejándose de cero (−12,5 % → «-13 %»). |
| RDS-04 | Ausencia de dato | Todos | Sin dato se muestra «—»; un consumo igual a cero se muestra como cero. |
| RDS-05 | Tiempo relativo | Todos | El tiempo de cada alerta se muestra como «Ahora» (menos de 1 min), «Hace n min» (menos de 60 min), «Hace n h» (mismo día), «Ayer» (día anterior), «Hace n días» (de 2 a 6 días) o «dd/mm» (7 días o más), en hora de Colombia. |
| RDS-06 | Indicadores de alerta | Todos | Una alerta no leída lleva un punto relleno y una leída un círculo vacío; el color indica la severidad: rojo si es crítica, amarillo si es de advertencia y verde si es informativa. |
| RDS-07 | Marca de pico | Todos | La marca de pico se reconoce por su posición y su etiqueta «Pico», no solo por el color. No usa el color, la palabra ni el ícono de «Crítico», y su color no se usa para ningún estado. |
| RDS-08 | Tipografías | Todos | La interfaz usa Satoshi en los títulos, Inter en el texto y los controles y JetBrains Mono en los valores de consumo y costo. Si Satoshi no está en la compilación, los títulos se muestran con Inter. |

---

## 4. Fuera del alcance de esta versión

- Ingresar o editar lecturas de consumo a mano.
- Agregar, renombrar o eliminar zonas después de crear el hogar.
- Conectar medidores, sensores o dispositivos reales.
- Notificaciones push, por correo o por SMS sobre el consumo.
- Navegar a periodos anteriores en Historial con flechas o calendario.
- Generar o descargar reportes.
- Inteligencia artificial, predicciones y detección de patrones o anomalías.
- Chatbot.
- Datos del hogar (estrato, ciudad, número de personas), transición energética y huella de carbono.
- Administración de la plataforma: gestión global de usuarios, zonas, tarifas, umbrales y métricas.
- Suscripciones o planes de pago.
- Cambiar el idioma, la moneda o las unidades.
- Aceptación de una política de tratamiento de datos personales dentro de la aplicación.

---

## Anexo A · Parámetros de cálculo

Valores que usan los requisitos funcionales para clasificar estados y hacer cálculos. Son parámetros iniciales: pueden ajustarse sin cambiar los requisitos.

### Tabla A1 · Umbrales de estado

Un valor es **elevado** desde el primer umbral y **crítico** desde el segundo; por debajo del primero es **normal**. Los límites son inclusivos.

| Indicador | Se compara con | Elevado desde | Crítico desde | Condición adicional |
|---|---|---|---|---|
| Consumo actual | Promedio histórico de esa hora | +20 % | +40 % | Con menos de 7 días con dato: «Sin referencia suficiente» |
| Consumo actual con meta | Porción de la meta diaria que corresponde a esa hora según su peso habitual en el día | +20 % | +40 % | Solo si el miembro compara con la meta y hay meta activa |
| Acumulado de hoy | Promedio de lo acumulado hasta esa hora en los 30 días anteriores | +15 % | +30 % | — |
| Acumulado de hoy con meta | Límite diario (meta mensual ÷ días del mes) | 80 % del límite | 100 % del límite | Solo si el miembro compara con la meta y hay meta activa |
| Participación de una zona | Participación habitual de la zona a esa hora en los 30 días anteriores | +25 % | +50 % | El consumo de más debe ser de al menos 0,05 kWh |
| Consumo de una zona | Promedio histórico de la zona en esa hora (nunca la meta) | +30 % | +60 % | El consumo de más debe ser de al menos 0,05 kWh |
| Día completo (picos de Semana y Mes) | Promedio diario de los 30 días anteriores | +15 % | +30 % | — |

### Tabla A2 · Tramo del periodo anterior

| Periodo | Periodo actual | Tramo anterior con el que se compara |
|---|---|---|
| Día | Desde las 00:00 de hoy hasta el final de la última hora completa | Ayer, desde las 00:00 hasta la misma hora |
| Semana | Desde el lunes hasta el final de la última hora completa | La semana pasada, desde el lunes hasta el mismo día y hora |
| Mes | Desde el día 1 hasta el final de la última hora completa | El mes pasado, desde el día 1 hasta el mismo día y hora o, si es más corto, hasta su último día |

### Tabla A3 · Clasificación de la variación entre periodos

| Variación frente al tramo anterior | Clasificación |
|---|---|
| Por debajo de −5 % | Menor |
| Desde −5 % hasta antes de +10 % | Similar |
| Desde +10 % hasta antes de +25 % | Mayor |
| Desde +25 % | Muy mayor |

### Tabla A4 · Picos

| Vista | Qué se evalúa | Es pico si supera | Su estado se mide con |
|---|---|---|---|
| Día | Cada hora | Su promedio histórico de esa hora en al menos 10 % | Umbrales del consumo actual (tabla A1) |
| Semana y Mes | Cada día | El promedio diario de los 30 días anteriores en al menos 10 % | Umbrales del día completo (tabla A1) |

### Tabla A5 · Proyección al cierre del periodo

| Magnitud | Fórmula |
|---|---|
| Consumo proyectado (kWh) | Consumo ya acumulado en el periodo + promedio histórico de cada hora que falta de hoy + consumo diario promedio de los últimos 30 días × días completos que faltan |
| Costo proyectado (COP) | Costo ya acumulado + (consumo proyectado − consumo acumulado) × precio vigente hoy + cargo fijo mensual (solo en la vista Mes) |

### Tabla A6 · Referencia del cierre de mes

| Situación del hogar | Referencia |
|---|---|
| Tenía meta activa el último día del mes | La meta mensual |
| No tenía meta activa | Promedio diario de los días completos anteriores al mes (máximo los 90 más recientes) × días del mes |
| No tenía meta ni días completos anteriores | No hay referencia: no se crea la alerta de cierre de ese mes |
