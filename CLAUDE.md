# aithea-madre — agentes de Claude Code

Este repo guarda documentación. No copies datos personales ni secretos en los documentos.

## Agentes (`.claude/agents/`)
Úsalos en una sesión de Claude Code (web o terminal) diciendo, por ejemplo, «usa el agente auditor».

- `auditor` — audita la documentación (reglas de la oficina, secretos, datos personales).
- `seguridad` — busca secretos y datos personales. Si encuentra alguno, apunta solo la ruta del archivo.
- `documentador` — escribe o mejora textos en español sencillo. El resultado es un borrador.

## Reglas
- Trabaja en una rama y abre una PR en borrador. Solo Thea fusiona. Nunca hagas push forzado ni borres ramas.
- Nada de contraseñas, tokens, IPs completas ni datos personales en el repo. No toques nombres de teléfonos.
- Nada destructivo ni de pago sin que Thea lo pida.
- Escribe en español sencillo. No inventes datos.

Las ejecuciones automáticas las lanza la colmena en win1 (tarea programada). Las rutinas `[[programadas]]` están con `activa = false` hasta que Thea las encienda.
