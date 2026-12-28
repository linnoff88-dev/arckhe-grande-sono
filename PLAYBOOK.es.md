# Playbook: de la carpeta vacía a tu prueba de modelo

> Los archivos de la carpeta kit y FONTES.md solo existen en portugués.

## Qué vas a construir

Una prueba solo tuya: las tareas en las que la IA todavía se equivoca en tu trabajo, repetidas con cada modelo nuevo, con un marcador que dice qué cambió.

```
tarea que falla → guardar → pegar en el chat → registrar → marcador
                                  ↑                            |
                                  └───── modelo nuevo ─────────┘
```

## Antes de empezar

Python 3.8 o más reciente (probado con 3.12 en Linux, 27/12/2026) y un chat de IA. El programa es gratuito y no llama a ninguna IA.

## El árbol

```
grande-sono/
├── kit/
│   ├── esperar-ou-acelerar.md      la decisión en 4 preguntas
│   ├── tres-caminhos.md            los caminos, la escalera AL5 a AL7 y la ficha
│   └── meu-teste-de-modelo/
│       ├── meu_teste.py            guarda, registra y compara
│       ├── test_meu_teste.py       12 pruebas
│       └── exemplo/                5 tareas reales en 2 modelos
├── guia/                           la página, en 3 idiomas
└── FONTES.md                       de dónde salió cada dato
```

## Pasos

1. 🧠 **Descargar.** `git clone https://github.com/linnoff88-dev/arckhe-grande-sono.git && cd grande-sono/kit/meu-teste-de-modelo` (Grande Sono significa «Gran Sueño»)
2. ⚙️ **Comprobar.** `python3 -m unittest` → `Ran 12 tests` y `OK`
3. ⚙️ **Ver el ejemplo.** `(cd exemplo && python3 ../meu_teste.py placar)` → el marcador con `VOLTOU A ERRAR` (volvió a fallar) y `ESPERAR NÃO RESOLVE` (esperar no lo resuelve)
4. 🧠 **Guardar tu primera tarea.**
   `python3 meu_teste.py guardar --tarefa aviso --pedido "Escreva um aviso de 2 linhas dizendo que fechamos às 18h." --certo "2 linhas com o horário" --linhas 2 --contem 18h`
   → `Guardada: aviso` (guardada: aviso)
5. 🧠 **Probar en el chat.** `python3 meu_teste.py pedido --tarefa aviso` muestra el texto. Pégalo en una conversación nueva y guarda la respuesta en `resposta.txt`.
6. ⚙️ **Registrar.** `python3 meu_teste.py registrar --tarefa aviso --modelo "modelo A" --resposta resposta.txt` → `PASSOU` (pasó) o `AINDA ERRA` (todavía falla), con el motivo
7. ⚙️ **Comparar.** Con el modelo nuevo, repite los pasos 5 y 6 y ejecuta `python3 meu_teste.py placar`.

## Rehacer desde cero con tu IA

```
Crea un programa en Python, solo con la biblioteca estándar, sin llamar a ninguna IA ni a internet, con cuatro comandos: guardar (tarea, pedido, cómo sé que está bien, causa del error: límite de la IA o falta de una regla mía), pedido (muestra el texto para copiar), registrar (modelo y respuesta; verifica el total de palabras, líneas y fragmentos, o me pide que diga si pasó) y placar (tareas por modelo, lo que empezó a funcionar, lo que volvió a fallar, lo que puede esperar y lo que necesita una regla mía). Guarda todo en un archivo JSON y nunca borres una respuesta. Escribe las pruebas antes y muéstrame que pasan.
```

## Cuándo repetir

No hay programación automática: repite cuando salga un modelo que estés pensando en usar. Ejecuta cada tarea siempre con el mismo pedido, en una conversación nueva. Una sola respuesta es apenas una foto del momento; si la decisión es costosa, repite tres veces.

## Cuando algo salga mal

| Aparece | Qué hacer |
|---|---|
| `Só você sabe conferir esta.` (solo tú sabes verificar esta) | lee la respuesta y repite con `--passou` o `--falhou` |
| `A tarefa “…” já existe.` (la tarea “…” ya existe) | usa otro nombre; cambiar el pedido a mitad de camino arruina la comparación |
| `… está estragado ou não é deste programa.` (… está dañado o no es de este programa) | el archivo no se modificó; vuelve a la copia anterior |
| el programa acepta, pero el texto está mal | registra de nuevo con `--falhou --nota "o motivo"`; vale el registro más reciente |

## Siguiente paso

Cuando una tarea pase varias veces seguidas, completa la ficha del primer escalón en [tres-caminhos.md](kit/tres-caminhos.md).
