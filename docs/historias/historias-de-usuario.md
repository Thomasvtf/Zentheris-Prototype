# Zentheris · Historias de usuario del MVP

Versión 5.1 · 02/12/2026 (America/Bogota). Aprobada por Nicolás el 03/12/2026. Reemplaza a las historias de usuario v5.0 (HU5-01 a HU5-27), que pasan a histórico.

**Base:** especificación de requerimientos v2.3 (RF-001 a RF-096 y RNF-01 a RNF-22) y reglas de negocio v4.10. Cada historia indica los requisitos y las reglas que la respaldan; el detalle de umbrales y fórmulas está en el Anexo A de la especificación.

---

## Cómo leer cada historia

| Campo | Qué indica |
|---|---|
| ID y título | Identificador único (HU-01 a HU-36) y nombre corto de lo que la persona quiere lograr. |
| Épica | Módulo funcional al que pertenece la historia. Hay 6 épicas. |
| Prioridad | Importancia para el MVP (ver la tabla siguiente). |
| Actor | Quién se beneficia de la historia. |
| Historia | La narrativa: *Como* [actor], *quiero* [acción], *para* [beneficio]. |
| Criterios de aceptación | Condiciones verificables que deben cumplirse para dar la historia por terminada, incluidos los casos de error. |
| Trazabilidad | Requerimientos funcionales (RF), no funcionales (RNF) y reglas de negocio (RN) que respaldan la historia. |

| Prioridad | Significado |
|---|---|
| Alta | Sin ella el MVP no cumple su propósito: tener cuenta, crear el hogar y ver el consumo. |
| Media | Completa la experiencia del MVP y debe estar en la entrega final. |
| Baja | Mejora la experiencia; se construye después de las de prioridad alta y media. |

El estado de avance de cada historia (por hacer, en curso, hecha) se lleva en el tablero de Notion, no en este documento.

## Actores

| Actor | Quién es |
|---|---|
| Persona | Alguien sin cuenta o con el correo sin verificar. |
| Usuario | Cualquier persona con cuenta verificada que inicia sesión. |
| Usuario sin hogar | Usuario que todavía no pertenece a ningún hogar. |
| Miembro | Usuario que pertenece a un hogar con el rol de miembro. |
| Administrador | El único miembro de cada hogar con el rol de administrador. Puede hacer todo lo que hace un miembro. |

## Índice

| ID | Historia | Épica | Prioridad | Requisitos funcionales |
|---|---|---|---|---|
| HU-01 | Crear mi cuenta | Cuenta y acceso | Alta | RF-001, RF-002 |
| HU-02 | Verificar mi correo | Cuenta y acceso | Alta | RF-003, RF-006 |
| HU-03 | Iniciar sesión | Cuenta y acceso | Alta | RF-004, RF-005, RF-007 |
| HU-04 | Recuperar mi contraseña | Cuenta y acceso | Media | RF-010, RF-011 |
| HU-05 | Cerrar sesión | Cuenta y acceso | Media | RF-008, RF-009 |
| HU-06 | Editar mi perfil | Cuenta y acceso | Media | RF-014, RF-015, RF-016 |
| HU-07 | Cambiar mi contraseña | Cuenta y acceso | Baja | RF-012, RF-013 |
| HU-08 | Cambiar mi correo | Cuenta y acceso | Baja | RF-017, RF-018 |
| HU-09 | Eliminar mi cuenta | Cuenta y acceso | Media | RF-019, RF-020, RF-021 |
| HU-10 | Crear mi hogar | Hogar y consumo simulado | Alta | RF-022 a RF-026, RF-028, RF-029 |
| HU-11 | Tener historial desde el primer día | Hogar y consumo simulado | Alta | RF-027, RF-030 |
| HU-12 | Tener el consumo siempre al día | Hogar y consumo simulado | Alta | RF-031, RF-032, RF-033 |
| HU-13 | Ver el consumo de la última hora | Consulta del consumo | Alta | RF-034, RF-036, RF-037 |
| HU-14 | Ver cómo va mi consumo de hoy | Consulta del consumo | Alta | RF-038, RF-039 |
| HU-15 | Ver qué zona pesa más en el Panel | Consulta del consumo | Alta | RF-040, RF-041 |
| HU-16 | Ver el consumo en pesos | Consulta del consumo | Media | RF-042 |
| HU-17 | Consultar mis zonas | Consulta del consumo | Alta | RF-043, RF-044, RF-045 |
| HU-18 | Consultar un periodo y compararlo | Consulta del consumo | Alta | RF-046, RF-047 |
| HU-19 | Ver el gráfico del periodo | Consulta del consumo | Alta | RF-048, RF-049 |
| HU-20 | Identificar los picos del periodo | Consulta del consumo | Media | RF-050 |
| HU-21 | Conocer el costo y la proyección | Consulta del consumo | Media | RF-051, RF-052 |
| HU-22 | Recibir alertas de consumo alto | Alertas y consejos | Alta | RF-053, RF-056 |
| HU-23 | Recibir el resumen de cierre de mes | Alertas y consejos | Media | RF-054, RF-062 |
| HU-24 | Enterarme de nuevos miembros y consejos | Alertas y consejos | Baja | RF-055, RF-056 |
| HU-25 | Consultar mis alertas | Alertas y consejos | Alta | RF-035, RF-057 a RF-060 |
| HU-26 | Recibir consejos de ahorro | Alertas y consejos | Media | RF-061, RF-063, RF-064 |
| HU-27 | Seguir mis consejos | Alertas y consejos | Media | RF-063, RF-065, RF-066 |
| HU-28 | Configurar mis avisos y mi base de comparación | Configuración | Media | RF-067, RF-068 |
| HU-29 | Fijar la meta mensual | Configuración | Media | RF-069 a RF-072 |
| HU-30 | Configurar la tarifa | Configuración | Media | RF-073 a RF-077 |
| HU-31 | Ver las fuentes de datos | Configuración | Baja | RF-078, RF-079, RF-080 |
| HU-32 | Invitar a alguien a mi hogar | Miembros y permisos | Alta | RF-082, RF-083 |
| HU-33 | Responder una invitación | Miembros y permisos | Alta | RF-084, RF-085, RF-086 |
| HU-34 | Gestionar miembros e invitaciones | Miembros y permisos | Media | RF-081, RF-087, RF-088, RF-089, RF-092 |
| HU-35 | Salir del hogar | Miembros y permisos | Media | RF-090, RF-091 |
| HU-36 | Gestionar los permisos del hogar | Miembros y permisos | Alta | RF-093 a RF-096 |

---

## 1. Cuenta y acceso

### HU-01 · Crear mi cuenta

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Alta |
| Actor | Persona |
| Historia | Como persona nueva, quiero crear mi cuenta con mi correo, para empezar a usar Zentheris. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | El formulario pide nombre completo, correo, celular (opcional), contraseña y confirmación de la contraseña. |
| CA-2 | Mientras escribo la contraseña, veo cuáles requisitos cumple: mínimo 8 caracteres, al menos una mayúscula y al menos un número. |
| CA-3 | Si falta un requisito o la confirmación no coincide, no puedo enviar el formulario y veo qué falta. |
| CA-4 | Con datos válidos, la cuenta se crea, recibo un enlace de verificación en mi correo y veo «Revisa tu correo». |
| CA-5 | Si el correo ya tiene cuenta, no se crea otra y veo el mismo «Revisa tu correo», sin saber que existía. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-001, RF-002 |
| RNF | RNF-05, RNF-08, RNF-09 |
| RN | RN-I-01, RN-IX-01, RN-IX-02 |

### HU-02 · Verificar mi correo

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Alta |
| Actor | Persona |
| Historia | Como persona recién registrada, quiero verificar mi correo, para poder iniciar sesión con una cuenta que es mía. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al abrir el enlace de verificación vigente, mi correo queda verificado y puedo iniciar sesión. |
| CA-2 | Si el enlace venció, veo un aviso y mi correo sigue sin verificar. |
| CA-3 | Si intento iniciar sesión sin haber verificado el correo, no entro y veo que primero debo verificarlo. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-003, RF-006 |
| RNF | RNF-07 |
| RN | RN-IX-03 |

### HU-03 · Iniciar sesión

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Alta |
| Actor | Usuario |
| Historia | Como usuario, quiero iniciar sesión y llegar directo a la pantalla que me corresponde, para seguir donde lo necesito sin pasos de más. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Con correo y contraseña correctos, inicio sesión. |
| CA-2 | Si alguno de los dos es incorrecto, no entro y el mensaje no dice cuál dato falló. |
| CA-3 | En mi primer acceso se crea mi ficha de perfil con el nombre y el teléfono del registro, y mis preferencias con los valores por defecto. |
| CA-4 | Si pertenezco a un hogar, llego al Panel principal. |
| CA-5 | Si no tengo hogar y tengo una invitación pendiente, llego a Invitación recibida. |
| CA-6 | Si no tengo hogar ni invitaciones, llego al Onboarding. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-004, RF-005, RF-007 |
| RNF | RNF-06, RNF-08 |
| RN | RN-I-01, RN-X-01 |

### HU-04 · Recuperar mi contraseña

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Media |
| Actor | Persona, Usuario |
| Historia | Como usuario que olvidó su contraseña, quiero restablecerla desde mi correo, para volver a entrar a mi cuenta. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En «¿Olvidaste tu contraseña?» escribo mi correo y veo un mensaje de confirmación, exista o no una cuenta con ese correo. |
| CA-2 | Si el correo tiene cuenta, recibo un enlace de restablecimiento. |
| CA-3 | Con el enlace vigente defino una contraseña nueva que cumple los tres requisitos, y esa reemplaza a la anterior. |
| CA-4 | Si el enlace venció, veo un aviso y mi contraseña no cambia. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-010, RF-011 |
| RNF | RNF-05, RNF-08 |
| RN | RN-I-01, RN-IX-02, RN-IX-04 |

### HU-05 · Cerrar sesión

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Media |
| Actor | Miembro, Administrador, Usuario sin hogar |
| Historia | Como usuario, quiero cerrar mi sesión, para que nadie más use mi cuenta en este teléfono. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Desde Configuración, «Cerrar sesión» cierra mi sesión en este dispositivo y me lleva a la pantalla de inicio. |
| CA-2 | En el Onboarding o en Invitación recibida, «Cerrar sesión» me pide confirmación antes de salir. |
| CA-3 | Al confirmar en el Onboarding, se descartan los datos del hogar que había escrito, mi cuenta se conserva y en el siguiente acceso empiezo el Onboarding desde el primer paso. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-008, RF-009 |
| RNF | RNF-06 |
| RN | RN-IX-08 |

### HU-06 · Editar mi perfil

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero editar mi nombre, mi teléfono y mi foto, para que mi familia me reconozca en el hogar. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Editar perfil cambio mi nombre completo y mi teléfono, y al guardar quedan actualizados. |
| CA-2 | Si dejo el nombre vacío, no puedo guardar; el teléfono sí puede quedar vacío. |
| CA-3 | Puedo subir una foto JPG, PNG o WebP de máximo 2 MB y queda como mi foto de perfil. |
| CA-4 | Si la imagen tiene otro formato o pesa más, veo el motivo y conservo la foto anterior. |
| CA-5 | Puedo eliminar mi foto; sin foto veo un avatar con mis iniciales. |
| CA-6 | Mi nombre y mi foto solo los ven los miembros activos de mi hogar. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-014, RF-015, RF-016 |
| RNF | RNF-09 |
| RN | RN-I-02, RN-IX-07 |

### HU-07 · Cambiar mi contraseña

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Baja |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero cambiar mi contraseña, para mantener segura mi cuenta. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Primero escribo mi contraseña actual; los campos de la nueva solo se habilitan si es correcta. |
| CA-2 | Si la actual es incorrecta, veo un error y los campos de la nueva siguen deshabilitados. |
| CA-3 | La nueva contraseña debe cumplir los tres requisitos; al guardarla reemplaza a la actual. |
| CA-4 | Si la nueva es igual a la actual, el cambio se rechaza y se me pide una distinta. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-012, RF-013 |
| RNF | RNF-05 |
| RN | RN-IX-02, RN-IX-05 |

### HU-08 · Cambiar mi correo

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Baja |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero cambiar el correo de mi cuenta, para seguir recibiendo los avisos en el correo que uso hoy. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Gestionar correo veo mi correo actual sin poder editarlo en ese campo. |
| CA-2 | Al escribir y confirmar un correo nuevo, recibo un enlace de confirmación en ese correo. |
| CA-3 | Mientras no confirme, mi cuenta sigue con el correo actual. |
| CA-4 | Al abrir el enlace vigente, mi correo cambia por el nuevo. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-017, RF-018 |
| RNF | RNF-07 |
| RN | RN-IX-06 |

### HU-09 · Eliminar mi cuenta

| Campo | Detalle |
|---|---|
| Épica | 1. Cuenta y acceso |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero eliminar mi cuenta, para que mis datos personales dejen de estar en Zentheris. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Antes de eliminar veo una confirmación que advierte que no se puede deshacer. |
| CA-2 | Al confirmar, se borran mi cuenta, nombre, teléfono, foto, preferencias y mi registro de alertas leídas y consejos completados; mi membresía termina y mi sesión se cierra. |
| CA-3 | Si el hogar conserva otros miembros, su consumo, zonas, tarifas, metas, alertas y consejos se mantienen, sin ningún vínculo conmigo. |
| CA-4 | Si soy administrador y hay otros miembros activos, no puedo eliminar la cuenta, nada cambia y se me indica que primero transfiera la administración. |
| CA-5 | Si soy administrador y el único miembro, al confirmar se elimina también el hogar con todos sus datos. |
| CA-6 | Si algo falla durante la eliminación, no queda ningún cambio a medias. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-019, RF-020, RF-021 |
| RNF | RNF-09, RNF-10, RNF-12 |
| RN | RN-IX-09, RN-XIX-01 |

---

## 2. Hogar y consumo simulado

### HU-10 · Crear mi hogar

| Campo | Detalle |
|---|---|
| Épica | 2. Hogar y consumo simulado |
| Prioridad | Alta |
| Actor | Usuario sin hogar |
| Historia | Como usuario sin hogar, quiero crear mi hogar indicando el tipo de vivienda y sus zonas, para empezar a ver su consumo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En el primer paso escribo el nombre del hogar y elijo el tipo de vivienda (apartamento, casa, apartaestudio, dúplex o casa campestre); sin ambos no paso a las zonas. |
| CA-2 | En un apartaestudio solo veo cocina, sala, dormitorio, baño, oficina y lavandería; puedo elegir máximo 5 zonas y necesito al menos 3 básicas, y veo el motivo de cada bloqueo. |
| CA-3 | En los demás tipos veo las 9 zonas, con cocina, sala, dormitorio y baño ya elegidas y sin poder quitarlas; si lo intento, veo el motivo. |
| CA-4 | Si cambio el tipo de vivienda con zonas ya elegidas, se quitan las que no aplican, se agregan las obligatorias y veo un aviso del ajuste. |
| CA-5 | Al confirmar, veo una pantalla de carga y el hogar se crea conmigo como administrador, con las zonas elegidas y los permisos por defecto. |
| CA-6 | Si algo falla, no queda nada del hogar guardado y veo un error con «Reintentar». |
| CA-7 | La creación se rechaza sin crear nada si las zonas no cumplen las restricciones del tipo, aunque la solicitud no venga de la app, o si ya soy miembro de otro hogar. |
| CA-8 | Después de crear el hogar no puedo agregar, renombrar ni eliminar zonas. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-022, RF-023, RF-024, RF-025, RF-026, RF-028, RF-029 |
| RNF | RNF-02, RNF-07, RNF-10, RNF-11 |
| RN | RN-II-01, RN-II-05, RN-III-01, RN-III-02, RN-X-02, RN-X-03, RN-X-09 |

### HU-11 · Tener historial desde el primer día

| Campo | Detalle |
|---|---|
| Épica | 2. Hogar y consumo simulado |
| Prioridad | Alta |
| Actor | Administrador |
| Historia | Como administrador que acaba de crear su hogar, quiero ver consumo de los últimos 30 días desde el primer ingreso, para tener con qué comparar desde el comienzo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al crearse el hogar, cada zona tiene consumo simulado para las 720 horas completas de los 30 días anteriores. |
| CA-2 | Mientras se genera, la app muestra la pantalla de carga; con 9 zonas termina en 10 segundos o menos en al menos el 95 % de los casos. |
| CA-3 | Al hogar se le asigna uno de 5 perfiles de consumo; el mismo tipo de vivienda con las mismas zonas recibe siempre el mismo perfil. |
| CA-4 | Si el perfil que corresponde no existe o está inactivo, se asigna «Consumo eficiente». |
| CA-5 | El perfil no cambia después y no se muestra a los miembros. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-027, RF-030 |
| RNF | RNF-02, RNF-13, RNF-14 |
| RN | RN-IV-01, RN-IV-02, RN-X-03, RN-X-04 |

### HU-12 · Tener el consumo siempre al día

| Campo | Detalle |
|---|---|
| Épica | 2. Hogar y consumo simulado |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero que el consumo de mi hogar se actualice solo cada hora, para consultarlo sin registrar nada a mano. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al terminar cada hora se genera un valor de consumo simulado en kWh para cada zona elegida en el Onboarding, y para ninguna otra. |
| CA-2 | Si el servidor estuvo detenido, antes de responder una consulta de consumo, alertas o consejos se generan todas las horas completas que falten. |
| CA-3 | Nunca hay dos valores para la misma zona y hora, aunque lleguen consultas al mismo tiempo. |
| CA-4 | Con el mismo hogar, zona, hora y versión del modelo, el valor generado es siempre el mismo. |
| CA-5 | Ningún usuario puede ingresar ni modificar valores de consumo. |
| CA-6 | El consumo queda marcado como simulado, y la ausencia de dato se distingue de un consumo igual a cero. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-031, RF-032, RF-033 |
| RNF | RNF-03, RNF-11, RNF-13, RNF-14, RNF-22 |
| RN | RN-IV-03, RN-IV-04, RN-IV-05, RN-IV-06, RN-IV-07 |

---

## 3. Consulta del consumo

### HU-13 · Ver el consumo de la última hora

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver en el Panel principal cuánto consumió mi hogar en la última hora y si es normal, para saber de un vistazo cómo vamos. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | El Panel me saluda por mi primer nombre con «Buenos días», «Buenas tardes» o «Buenas noches» según la hora de Colombia. |
| CA-2 | Veo la potencia promedio del hogar en la última hora completa en kW, con el intervalo de esa hora (por ejemplo, «14:00–15:00»). |
| CA-3 | Veo la diferencia porcentual frente a la hora anterior. |
| CA-4 | Veo el estado (Normal, Elevado o Crítico) con su palabra, su ícono y su color, frente al promedio histórico de esa hora o frente a la meta si así lo elegí y hay meta activa. |
| CA-5 | Si el hogar tiene menos de 7 días con dato, veo «Sin referencia suficiente» en lugar del estado. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-034, RF-036, RF-037 |
| RNF | RNF-02, RNF-16, RNF-17 |
| RN | RN-XI-01, RN-XI-02, RN-XI-03, RN-XI-07, RN-XI-09, RN-XII-01 |

### HU-14 · Ver cómo va mi consumo de hoy

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver cuánto llevamos consumido hoy y si vamos bien, para ajustar el uso antes de que termine el día. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Veo el consumo del hogar en kWh desde las 00:00 de hoy hasta el final de la última hora completa. |
| CA-2 | Veo su estado frente al promedio acumulado a esa misma hora. |
| CA-3 | Si comparo con la meta y hay meta activa, el estado se calcula frente al límite diario, que se muestra con el texto «Límite». |
| CA-4 | Sin meta activa, no aparece el texto «Límite». |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-038, RF-039 |
| RNF | RNF-16, RNF-17 |
| RN | RN-XI-02, RN-XI-04, RN-XI-07 |

### HU-15 · Ver qué zona pesa más en el Panel

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver en el Panel cuánto aporta cada zona al consumo, para saber dónde se está gastando más. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Las zonas aparecen en orden alfabético con su participación en la última hora completa. |
| CA-2 | Cada zona muestra el estado de su participación frente a su participación habitual a esa hora. |
| CA-3 | Puedo cambiar entre vista larga y vista compacta. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-040, RF-041 |
| RNF | RNF-17, RNF-18 |
| RN | RN-XI-05, RN-XII-03, RN-XII-05 |

### HU-16 · Ver el consumo en pesos

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero cambiar las cards entre kW y pesos, para entender cuánto me cuesta lo que consumo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al elegir kW o COP, todas las cards de la pantalla cambian a esa unidad. |
| CA-2 | Si el hogar no tiene tarifa vigente, no aparece la opción COP y las cards de costo invitan a configurar la tarifa. |
| CA-3 | Los valores siguen el formato colombiano: coma decimal, kW con 2 decimales y pesos sin decimales. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-042 |
| RNF | RNF-15 |
| RN | RN-V-01, RN-XI-08, RN-XII-04, RN-XII-08 |

### HU-17 · Consultar mis zonas

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver todas las zonas y el detalle de cada una, para saber cuál consume más de lo habitual. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Zonas veo todas las zonas en orden alfabético, cada una con ícono, nombre, consumo de la última hora completa en kW y estado de participación. |
| CA-2 | Al tocar una zona se abre su pantalla. |
| CA-3 | La pantalla de la zona muestra su consumo de la última hora completa en kW con un gráfico, su estado de consumo y su participación con su estado. |
| CA-4 | El estado de consumo de la zona se compara siempre con su promedio histórico en esa hora, nunca con la meta. |
| CA-5 | No hay ninguna opción para editar la zona. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-043, RF-044, RF-045 |
| RNF | RNF-02, RNF-17 |
| RN | RN-XI-05, RN-XI-06, RN-XII-03, RN-XII-06, RN-XII-07 |

### HU-18 · Consultar un periodo y compararlo

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero consultar el consumo del día, la semana o el mes y compararlo con el periodo anterior, para saber si estamos mejorando. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al elegir Día (desde las 00:00 de hoy), Semana (desde el lunes) o Mes (desde el día 1), todas las cards de Historial se actualizan. |
| CA-2 | Veo el total del periodo en kWh hasta el final de la última hora completa. |
| CA-3 | Veo la comparación con el mismo tramo del periodo anterior, clasificada como menor, similar, mayor o muy mayor. |
| CA-4 | Si al tramo anterior le falta consumo en alguna hora, veo «No hay datos» en lugar de la comparación. |
| CA-5 | No hay flechas ni calendario: solo los botones Día, Semana y Mes. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-046, RF-047 |
| RNF | RNF-02, RNF-14, RNF-16 |
| RN | RN-XIII-01, RN-XIII-02, RN-XIII-06 |

### HU-19 · Ver el gráfico del periodo

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver el consumo del periodo en un gráfico, para notar cuándo y dónde se consume más. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Puedo ver el consumo del periodo en barras o en línea. |
| CA-2 | El gráfico muestra el hogar completo (General) o la zona que elija en el filtro. |
| CA-3 | Con el filtro General también puedo ver un anillo con la participación de cada zona. |
| CA-4 | Si hay más de 4 zonas, el anillo muestra las 4 mayores y agrupa el resto en «Otras zonas»; la lista junto al anillo muestra todas con su porcentaje. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-048, RF-049 |
| RNF | RNF-17, RNF-18 |
| RN | RN-XIII-04 |

### HU-20 · Identificar los picos del periodo

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver los picos de consumo del periodo, para saber en qué momento se disparó el gasto. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | El pico más alto del periodo aparece marcado en el gráfico con la etiqueta «Pico». |
| CA-2 | Una card muestra el pico más reciente con su estado escrito en texto. |
| CA-3 | Si no hubo picos, la card dice «Sin picos en este periodo». |
| CA-4 | La marca del pico se distingue visualmente del estado «Crítico». |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-050 |
| RNF | RNF-17 |
| RN | RN-XIII-03, RN-XIII-04 |

### HU-21 · Conocer el costo y la proyección

| Campo | Detalle |
|---|---|
| Épica | 3. Consulta del consumo |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver cuánto llevamos gastado en el periodo y cuánto proyecta al cierre, para anticipar la factura. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Si el hogar tiene tarifa, veo el costo del periodo en COP calculado con la tarifa vigente en cada fecha. |
| CA-2 | El cargo fijo mensual se suma solo en la vista Mes. |
| CA-3 | Veo la proyección del consumo y del costo al cierre del periodo. |
| CA-4 | Sin tarifa, no veo valores en pesos y la card de costo invita a configurar la tarifa. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-051, RF-052 |
| RNF | RNF-14 |
| RN | RN-V-01, RN-V-02, RN-XI-08, RN-XIII-05 |

---

## 4. Alertas y consejos

### HU-22 · Recibir alertas de consumo alto

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero recibir una alerta cuando una zona consume más de lo habitual, para actuar a tiempo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Cuando una zona queda en estado elevado en una hora recién generada, se crea una alerta de advertencia para esa zona; si queda en crítico, una alerta crítica. |
| CA-2 | El consumo del historial inicial nunca genera alertas. |
| CA-3 | Para un mismo tipo de alerta, zona y día se crea como máximo una alerta. |
| CA-4 | La alerta llega al administrador y a los miembros con el permiso de recibir alertas en el momento de crearla, salvo a quien tenga apagado el interruptor Alertas. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-053, RF-056 |
| RNF | RNF-11, RNF-19 |
| RN | RN-VI-01, RN-VI-02, RN-XIV-06, RN-XIV-07, RN-XIV-08, RN-VIII-01 |

### HU-23 · Recibir el resumen de cierre de mes

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero saber al empezar el mes si el anterior quedó dentro o por encima de lo esperado, para decidir si cambiamos hábitos. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En la primera generación de consumo después de las 00:00 del día 1 se crea la alerta de cierre del mes anterior. |
| CA-2 | La alerta es informativa si el consumo quedó igual o por debajo de la referencia del cierre, y de advertencia si la superó. |
| CA-3 | Si el mes superó la referencia, también se crea un consejo general con prioridad baja. |
| CA-4 | No se crea la alerta si no hay referencia, ni para meses que terminaron antes de crear el hogar. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-054, RF-062 |
| RNF | RNF-16, RNF-19 |
| RN | RN-XIV-07, RN-XV-07 |

### HU-24 · Enterarme de nuevos miembros y consejos

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Baja |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero que me avisen cuando alguien se une al hogar o cuando hay un consejo nuevo, para estar al tanto de lo que pasa en el hogar. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Cuando alguien se une al hogar, los demás miembros reciben una alerta informativa «[Nombre] se unió al hogar». |
| CA-2 | Cuando se crea un consejo, se crea una alerta informativa que avisa de la recomendación nueva. |
| CA-3 | Quien tenga apagado el interruptor Alertas no recibe el aviso de nuevo miembro, y quien tenga apagado Consejos no recibe el de nuevo consejo. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-055, RF-056 |
| RNF | RNF-19 |
| RN | RN-VI-03, RN-VI-04, RN-X-06, RN-XIV-07 |

### HU-25 · Consultar mis alertas

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Alta |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero revisar mis alertas en un solo lugar, para enterarme de lo importante y saber cuáles ya vi. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Si tengo alertas sin leer, la campana del Panel muestra un indicador; al tocarla se abre Alertas. |
| CA-2 | Las alertas aparecen de la más reciente a la más antigua, cada una con su tiempo relativo, si está leída o no y su severidad (crítica, advertencia o informativa). |
| CA-3 | Puedo filtrar por Todas, Consumos, Consejos o Información. |
| CA-4 | Al abrir Alertas se marcan como leídas solo las no leídas que veo con el filtro elegido, y solo para mí. |
| CA-5 | Una alerta leída deja de mostrarse 7 días después de leerla, sin borrarse; las no leídas nunca se ocultan. |
| CA-6 | Si no tengo alertas, veo un estado vacío. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-035, RF-057, RF-058, RF-059, RF-060 |
| RNF | RNF-02, RNF-12, RNF-17 |
| RN | RN-VI-05, RN-XII-02, RN-XIV-01, RN-XIV-02, RN-XIV-03, RN-XIV-04, RN-XIV-05, RN-XIV-09 |

### HU-26 · Recibir consejos de ahorro

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero recibir consejos cuando una zona consume más de lo normal, para saber qué hacer para ahorrar. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Cuando una zona queda en estado elevado en una hora recién generada, se crea un consejo para esa zona con prioridad media; si queda en crítico, con prioridad alta. |
| CA-2 | El consumo del historial inicial nunca genera consejos. |
| CA-3 | Un consejo pendiente se muestra 7 días desde su creación, y mientras esté vigente no se crea otro de la misma causa y zona. |
| CA-4 | El consejo nuevo usa la variante de texto que no usó el anterior de esa causa y zona. |
| CA-5 | El consejo se asigna a todos los miembros activos en ese momento; quien se une después no recibe los anteriores. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-061, RF-063, RF-064 |
| RNF | RNF-19 |
| RN | RN-XV-01, RN-XV-05, RN-XV-06, RN-XV-07, RN-VIII-01 |

### HU-27 · Seguir mis consejos

| Campo | Detalle |
|---|---|
| Épica | 4. Alertas y consejos |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero marcar los consejos que ya apliqué, para llevar mi propio seguimiento. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Los consejos pendientes aparecen de mayor a menor prioridad y, al final, los completados con menor opacidad. |
| CA-2 | Al marcar un consejo pasa a completado, y al desmarcarlo vuelve a pendiente; en ambos casos solo para mí. |
| CA-3 | Un consejo completado se deja de mostrar 7 días después, sin borrarse. |
| CA-4 | Sin pendientes, veo la card «Todo bajo control» encima de los completados visibles. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-063, RF-065, RF-066 |
| RNF | RNF-02, RNF-12 |
| RN | RN-VI-05, RN-XV-02, RN-XV-03, RN-XV-04 |

---

## 5. Configuración

### HU-28 · Configurar mis avisos y mi base de comparación

| Campo | Detalle |
|---|---|
| Épica | 5. Configuración |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero decidir qué avisos recibo y si mi consumo se compara con la meta o con el promedio, para adaptar la app a lo que me interesa. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Configuración puedo encender o apagar los interruptores Alertas y Consejos, y la elección se guarda solo para mí. |
| CA-2 | Con el interruptor Meta de consumo encendido, mis cards se comparan con la meta del hogar. |
| CA-3 | Apagado (valor por defecto) o sin meta activa, mis cards se comparan con el promedio histórico. |
| CA-4 | Mis elecciones no cambian lo que ven los demás miembros. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-067, RF-068 |
| RNF | — |
| RN | RN-VI-04, RN-VII-01, RN-XI-03, RN-XVI-01, RN-XVI-02, RN-XVI-03 |

### HU-29 · Fijar la meta mensual

| Campo | Detalle |
|---|---|
| Épica | 5. Configuración |
| Prioridad | Media |
| Actor | Administrador, Miembro con permiso de modificar metas |
| Historia | Como administrador, quiero fijar una meta mensual de consumo, para que el hogar tenga un objetivo de ahorro claro. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Puedo guardar una meta mensual en kWh mayor que 0 con su tipo (ahorro, eficiencia o presupuesto), y queda activa desde ese día. |
| CA-2 | Si la meta está vacía o es menor o igual a 0, se rechaza y veo el motivo. |
| CA-3 | Mientras escribo veo el equivalente por día de la meta y, como referencia, el consumo diario promedio de los últimos 30 días. |
| CA-4 | Al guardar una meta nueva, la anterior queda inactiva y se conserva sin mostrarse. |
| CA-5 | Un miembro sin el permiso de modificar metas ve la meta pero no puede cambiarla. |
| CA-6 | El hogar nunca tiene más de una meta activa, aunque se guarden dos al mismo tiempo. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-069, RF-070, RF-071, RF-072 |
| RNF | RNF-07, RNF-11, RNF-12 |
| RN | RN-V-03, RN-XVI-04, RN-XVII-04 |

### HU-30 · Configurar la tarifa

| Campo | Detalle |
|---|---|
| Épica | 5. Configuración |
| Prioridad | Media |
| Actor | Administrador |
| Historia | Como administrador, quiero registrar la tarifa de energía del hogar, para que la app estime cuánto cuesta el consumo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Puedo guardar un valor por kWh mayor o igual a 0 y un mes de inicio; la tarifa rige desde el día 1 de ese mes. |
| CA-2 | El operador (de la lista aprobada) y el cargo fijo mensual son opcionales; el cargo fijo, si lo escribo, debe ser mayor o igual a 0. |
| CA-3 | Si el mes de inicio es futuro, o igual o anterior al de la tarifa vigente, la tarifa se rechaza sin guardar nada y veo el motivo; en el segundo caso, también desde qué fecha rige la vigente. |
| CA-4 | Al guardar una tarifa nueva, la anterior termina el día antes del inicio de la nueva y se conserva. |
| CA-5 | La pantalla advierte que la estimación puede no incluir subsidios, contribuciones u otros cobros. |
| CA-6 | Los miembros que no son administradores ven la tarifa sin poder cambiarla. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-073, RF-074, RF-075, RF-076, RF-077 |
| RNF | RNF-07, RNF-11, RNF-12 |
| RN | RN-V-01, RN-V-02, RN-XVI-05 |

### HU-31 · Ver las fuentes de datos

| Campo | Detalle |
|---|---|
| Épica | 5. Configuración |
| Prioridad | Baja |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero ver de dónde vienen los datos de consumo, para confiar en lo que muestra la app. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Veo la fuente principal y un sensor por zona, cada sensor con su consumo de la última hora completa en kW y su estado. |
| CA-2 | La fuente principal muestra la suma de sus sensores activos, o ningún valor si a alguno le falta el consumo de la última hora. |
| CA-3 | Cada sensor aparece como «Pausado», «Sin datos» o «Activo» según corresponda. |
| CA-4 | No puedo agregar, conectar, editar ni eliminar fuentes. |
| CA-5 | Sin el permiso de ver el consumo actual, veo los nombres y estados de las fuentes, pero no los valores en kW. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-078, RF-079, RF-080 |
| RNF | RNF-14, RNF-22 |
| RN | RN-III-03, RN-XVI-06, RN-XVII-01 |

---

## 6. Miembros y permisos

### HU-32 · Invitar a alguien a mi hogar

| Campo | Detalle |
|---|---|
| Épica | 6. Miembros y permisos |
| Prioridad | Alta |
| Actor | Administrador |
| Historia | Como administrador, quiero invitar a mi familia por correo, para que también puedan ver el consumo del hogar. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al invitar a un correo, la persona recibe un enlace válido por 7 días. |
| CA-2 | Si el correo no se puede enviar, la invitación no se guarda y veo un error. |
| CA-3 | La invitación se rechaza sin enviar correo, mostrando el motivo, si el correo ya es miembro activo del hogar o ya tiene una invitación pendiente en él. |
| CA-4 | También se rechaza si los miembros activos más las invitaciones pendientes ya suman 5, o si el hogar ya creó 20 invitaciones ese día, contando las canceladas. |
| CA-5 | El rechazo no revela si el correo tiene cuenta o pertenece a otro hogar. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-082, RF-083 |
| RNF | RNF-07, RNF-08, RNF-10 |
| RN | RN-II-02, RN-X-05, RN-X-08 |

### HU-33 · Responder una invitación

| Campo | Detalle |
|---|---|
| Épica | 6. Miembros y permisos |
| Prioridad | Alta |
| Actor | Usuario sin hogar |
| Historia | Como persona invitada, quiero aceptar o rechazar la invitación a un hogar, para unirme al hogar de mi familia o decidir no hacerlo. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Invitación recibida veo el nombre del hogar y las opciones Aceptar y Rechazar. |
| CA-2 | Al aceptar una invitación vigente dirigida a mi correo, quedo como miembro del hogar y llego al Panel principal. |
| CA-3 | La aceptación se rechaza, con el motivo, si el correo no coincide, si ya soy miembro de otro hogar, si el hogar tiene 5 miembros activos o si la invitación está vencida, cancelada, rechazada o ya aceptada. |
| CA-4 | Al rechazar, la invitación queda marcada como rechazada. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-084, RF-085, RF-086 |
| RNF | RNF-07, RNF-11 |
| RN | RN-II-01, RN-II-02, RN-X-01, RN-X-06 |

### HU-34 · Gestionar miembros e invitaciones

| Campo | Detalle |
|---|---|
| Épica | 6. Miembros y permisos |
| Prioridad | Media |
| Actor | Administrador, Miembro |
| Historia | Como administrador, quiero ver y gestionar los miembros y las invitaciones del hogar, para decidir quién tiene acceso. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | En Administrar miembros veo el número de miembros activos y el nombre, rol y estado de cada uno; las invitaciones pendientes solo las ve el administrador. |
| CA-2 | Al confirmar la cancelación de una invitación pendiente, queda cancelada y su enlace deja de servir. |
| CA-3 | Al confirmar la expulsión de un miembro, su membresía termina. |
| CA-4 | Al confirmar la transferencia a otro miembro activo, esa persona pasa a ser administradora sin tener que aceptar, y yo quedo como miembro; si algo falla, ningún rol cambia. |
| CA-5 | Los miembros que no son administradores no ven las opciones de invitar, expulsar, transferir ni cancelar invitaciones. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-081, RF-087, RF-088, RF-089, RF-092 |
| RNF | RNF-07, RNF-10 |
| RN | RN-II-04, RN-X-07, RN-X-08, RN-XVI-07 |

### HU-35 · Salir del hogar

| Campo | Detalle |
|---|---|
| Épica | 6. Miembros y permisos |
| Prioridad | Media |
| Actor | Miembro, Administrador |
| Historia | Como miembro, quiero salir del hogar, para dejar de compartir y ver su información. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Al confirmar que quiero salir, mi membresía termina y queda registrada la fecha de salida. |
| CA-2 | Si soy administrador, no puedo salir y se me indica que primero transfiera la administración o, si soy el único miembro, que elimine mi cuenta. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-090, RF-091 |
| RNF | RNF-12 |
| RN | RN-II-04, RN-X-07 |

### HU-36 · Gestionar los permisos del hogar

| Campo | Detalle |
|---|---|
| Épica | 6. Miembros y permisos |
| Prioridad | Alta |
| Actor | Administrador, Miembro |
| Historia | Como administrador, quiero decidir qué pueden ver y hacer los miembros, para controlar la información del hogar. |

**Criterios de aceptación**

| # | Criterio |
|---|---|
| CA-1 | Puedo activar o desactivar cuatro permisos (ver consumo actual, ver historial, recibir alertas y modificar metas), y cada cambio aplica a todos los miembros. |
| CA-2 | Al crear el hogar, los tres primeros permisos están activos y el de modificar metas desactivado. |
| CA-3 | Los miembros que no son administradores ven los permisos sin poder cambiarlos. |
| CA-4 | Sin ver consumo actual, las cards de datos del Panel, de Zonas y de cada zona se reemplazan por un mensaje de falta de permiso, con el encabezado y el saludo visibles. |
| CA-5 | Sin ver historial, pasa lo mismo con las cards de Historial; sin recibir alertas, no se muestran la campana ni la pantalla Alertas. |
| CA-6 | El administrador tiene acceso a todas las pantallas y acciones, sin importar cómo estén los permisos. |
| CA-7 | Una acción sin el permiso necesario se rechaza también en el servidor, aunque no venga de la app. |

**Trazabilidad**

| Tipo | Identificadores |
|---|---|
| RF | RF-093, RF-094, RF-095, RF-096 |
| RNF | RNF-06, RNF-07 |
| RN | RN-I-03, RN-II-03, RN-X-08, RN-XVII-01, RN-XVII-02, RN-XVII-03, RN-XVII-04, RN-XVII-05 |

---

## 7. Requisitos no funcionales transversales

Estos requisitos aplican a todas las historias y se verifican con cada una de ellas. Algunas historias los citan además en su trazabilidad cuando son centrales para sus criterios.

| Requisito | Qué exige en todas las historias |
|---|---|
| RNF-01 | La app funciona en teléfonos Android e iOS. |
| RNF-04 | Toda la comunicación entre la app y el servidor va cifrada. |
| RNF-06 | Solo se atienden solicitudes de una sesión válida y cada usuario ve solo los datos de su hogar. |
| RNF-15 | Todos los textos están en español de Colombia, sin términos técnicos. |
| RNF-16 | Fechas y horas en hora de Colombia. |
| RNF-17 | Cada estado se muestra con palabra e ícono, además del color, con el contraste mínimo. |
| RNF-18 | Las pantallas se ven completas desde 360 px de ancho. |
| RNF-20 | El código se organiza por módulos según la funcionalidad. |
| RNF-21 | Cada operación entre la app y el servidor está descrita en la especificación de la interfaz. |

---

## 8. Correspondencia con la versión 5.0

| v5.0 | v5.1 | Cambio |
|---|---|---|
| HU5-01 | HU-01, HU-02 | La verificación del correo pasa a su propia historia. |
| HU5-02 | HU-03 | Sin cambios de alcance; se agregan criterios de error. |
| HU5-03 | HU-04 | Sin cambios de alcance. |
| HU5-04 | HU-07 | Sin cambios de alcance. |
| HU5-05 | HU-08 | Sin cambios de alcance. |
| HU5-06 | HU-06 | Se agregan formato y tamaño de la foto. |
| HU5-07 | HU-05 | Sin cambios de alcance. |
| HU5-08 | HU-09 | Se agrega qué se borra y qué se conserva. |
| HU5-09 | HU-10 | Se separan los criterios por tipo de vivienda. |
| HU5-10 | HU-11, HU-12 | La generación de cada hora y la recuperación de horas pasan a HU-12. |
| HU5-11 | HU-13, HU-16 | El selector kW/COP pasa a su propia historia. |
| HU5-12 | HU-14 | Sin cambios de alcance. |
| HU5-13 | HU-15 | Sin cambios de alcance. |
| HU5-14 | HU-17 | Se une con la lista de zonas. |
| HU5-15 | HU-18, HU-19, HU-20, HU-21 | Se divide en periodo, gráfico, picos y costo. |
| HU5-16 | HU-36 | El efecto de no tener un permiso queda con la gestión de permisos. |
| HU5-17 | HU-22 | Sin cambios de alcance. |
| HU5-18 | HU-25 | Se agrega la campana del Panel. |
| HU5-19 | HU-26, HU-27 | Se separa la generación de consejos de su seguimiento. |
| HU5-20 | HU-23 | Sin cambios de alcance. |
| HU5-21 | HU-28 | Sin cambios de alcance. |
| HU5-22 | HU-29 | Se agrega la regla de una sola meta activa. |
| HU5-23 | HU-30 | Mes de inicio corregido: no puede ser futuro y debe ser posterior al de la tarifa vigente. |
| HU5-24 | HU-31 | Sin cambios de alcance. |
| HU5-25 | HU-32 | Se agrega el límite de 20 invitaciones por día. |
| HU5-26 | HU-33 | Sin cambios de alcance. |
| HU5-27 | HU-34, HU-35, HU-36 | Se divide en miembros e invitaciones, salida del hogar y permisos. |
| — | HU-24 | Nueva: avisos de nuevo miembro y nuevo consejo. |

**Cobertura:** las 36 historias cubren los 96 requerimientos funcionales (RF-001 a RF-096) y los 22 no funcionales, ya sea en la trazabilidad de una historia o en la sección 7. Fuera del MVP: transición energética, huella de carbono, reportes y descargas, chatbot, notificaciones push e inteligencia artificial.
