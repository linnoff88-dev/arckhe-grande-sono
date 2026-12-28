# ¿Grande Sono (Gran Sueño) o Manos a la Obra? Descubre qué puede esperar a la próxima IA

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![¿Grande Sono o Manos a la Obra?](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-grande-sono/guia/es/)

## Qué es

Estudias una herramienta de IA hasta tarde y, meses después, el modelo nuevo hace eso solo. Este kit gratuito te ayuda a decidir, tarea por tarea, si esperas a la próxima IA o si empiezas ahora. Trae una hoja con 4 preguntas, un programa que guarda lo que la IA todavía hace mal en tu trabajo y muestra qué cambió en el modelo nuevo, y la escalera para dejar a la IA trabajando mientras duermes. La decisión solo requiere un chat de IA; el programa requiere Python 3.

## 📖 Guía de uso

**https://linnoff88-dev.github.io/arckhe-grande-sono/guia/es/**

Construir desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)**

> Aviso: los archivos de la carpeta `kit` y `FONTES.md` solo existen en portugués.

## Pídeselo a tu IA

```
Quiero decidir si una tarea mía con IA puede esperar al próximo modelo o si vale la pena empezar ahora.
Hazme las preguntas, una a la vez, y espera mi respuesta: cuál es la tarea y el objetivo; para cuándo la necesito; qué hace mal la IA hoy; si el error es un límite de la IA o si falta una regla mía en el pedido; qué haría ahora que también serviría con el próximo modelo.
Al final, di: esperar o empezar, por qué, y qué debo guardar como prueba. Si falta una regla mía, escríbela conmigo.
Si puedes leer sitios web y manejar archivos, lee antes https://github.com/linnoff88-dev/arckhe-grande-sono y ofréceme el "meu teste de modelo" (mi prueba de modelo) del kit. No instales ni cambies nada sin mi sí. No pidas datos de clientes, de salud ni de mis finanzas.
```

## Cuánto cuesta

La guía, las hojas y el programa son gratuitos y abiertos. El programa se ejecuta en tu computadora y no llama a ninguna IA ni a ningún servicio de pago por uso. Para probar un modelo, usas el chat que ya tienes: muchos tienen un plan sin costo, con límite, y otros piden suscripción. Consulta el precio en el sitio oficial de cada uno.

## Qué incluye el kit

Este kit sirve para que sepas qué puede esperar a la próxima IA y en qué acelerar ya. Para eso, recibes:

**Las piezas principales**

- **[Esperar o acelerar](kit/esperar-ou-acelerar.md)**: la hoja con las 4 preguntas, las tablas y el espacio para tu decisión.
- **[Mi prueba de modelo](kit/meu-teste-de-modelo/meu_teste.py)**: guarda lo que la IA todavía hace mal y muestra qué cambió en el modelo nuevo.
- **[Los tres caminos y la escalera](kit/tres-caminhos.md)**: los escalones AL5 a AL7 y la ficha para soltar la primera tarea con un límite.

**Lo que viene incluido**

- **[Un ejemplo real](kit/meu-teste-de-modelo/exemplo/LEIA.md)**: 5 tareas nuestras en 2 modelos, con las respuestas completas y el marcador.
- **[Las pruebas del programa](kit/meu-teste-de-modelo/test_meu_teste.py)**: 12 comprobaciones automáticas.
- **[Playbook](PLAYBOOK.es.md)** y **[fuentes](FONTES.md)**: cómo montarlo desde cero, y de dónde salió cada dato.

---

## Instalación técnica

Python 3.8 o más reciente, solo biblioteca estándar. Probado en Linux con Python 3.12, el 27/12/2026. Los mensajes del programa están en portugués.

```bash
git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git
cd grande-sono/kit/meu-teste-de-modelo
python3 -m unittest
```

Guardar una tarea, llevar el pedido al chat, traer la respuesta y ver el marcador:

```bash
python3 meu_teste.py guardar --tarefa resumo --pedido "Resuma em exatamente 50 palavras: ..." --certo "50 palavras" --palavras 50
python3 meu_teste.py pedido --tarefa resumo
python3 meu_teste.py registrar --tarefa resumo --modelo "modelo A" --resposta resposta.txt
python3 meu_teste.py placar
```

| Opción de `guardar` | Lo que el programa comprueba solo |
|---|---|
| `--palavras N` · `--linhas N` | el total exacto de palabras o de líneas |
| `--min-linha N` · `--max-linha N` | el tamaño de cada línea, contando espacios |
| `--contem X` · `--nao-contem X` | un fragmento que debe estar o no puede estar (se puede repetir) |
| `--causa regra` | el error se debe a que falta una regla tuya; el marcador avisa que esperar no lo resuelve |

Sin ninguna de estas reglas, quien comprueba eres tú: usa `--passou` o `--falhou` al registrar. `--resposta -` lee el texto pegado en la terminal. Las anotaciones quedan en `meu-teste.json`, en la carpeta donde lo ejecutas; cámbialo con `--arquivo`, antes del comando. El archivo guarda las respuestas completas: no pongas en él datos de clientes.

Ejemplo listo: `cd exemplo && python3 ../meu_teste.py placar`.

## El proceso, de principio a fin

1. 🧠 **Decidir**: responde las 4 preguntas de [esperar-ou-acelerar.md](kit/esperar-ou-acelerar.md) para una tarea.
2. 🧠 **Guardar el error**: `python3 meu_teste.py guardar …`
3. 🧠 **Probar el modelo**: `python3 meu_teste.py pedido --tarefa …`, pega en el chat y guarda la respuesta.
4. ⚙️ **Registrar y comparar**: `python3 meu_teste.py registrar …` y `python3 meu_teste.py placar`.
5. 🧠 **Con cada modelo nuevo**: repite los pasos 3 y 4 con las mismas tareas.
6. 🧠 **Soltar un escalón**: completa la ficha de [tres-caminhos.md](kit/tres-caminhos.md).
7. 🤖 **Mantener el proyecto**: arte en `arte/gera.sh`; guía en `guia/` (PT, EN, ES). ⚙️ `git push` publica mediante GitHub Actions.
