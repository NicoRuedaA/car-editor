# car-editor

Programa para ver, conducir y ajustar los coches de [Open City](https://github.com/NicoRuedaA/open-city) en una explanada con líneas, sin abrir el juego. Está hecho con Rust y Bevy.

Trae 200 vehículos de la colección «Coches 3D»: turismos, furgonetas, camiones, ambulancias, patrullas, patinetes y monociclos. **Los modelos son de [@NecesitaTu](https://x.com/NecesitaTu)**, y se publican con su permiso ([créditos](#créditos)). Para añadir los tuyos: [COCHES.md](https://github.com/NicoRuedaA/open-city/blob/main/docs/COCHES.md).

![Un SEAT 600 en el eslalon, con la lista de coches a la izquierda y los ajustes a la derecha](fotos/editor.jpg)

| | |
| :---: | :---: |
| ![Un Ferrari 250 GT en el aire, al salir de la rampa](fotos/salto.jpg)<br>Rampas | ![Un SEAT 131 derrapando, con humo en las ruedas](fotos/derrape.jpg)<br>Derrape, con humo y marcas |
| ![Un Renault 5 con llamas en el escape](fotos/nitro.jpg)<br>Nitro | ![Un SEAT León con flechas dibujadas sobre las ruedas](fotos/fuerzas.jpg)<br>Peso y fuerzas en cada rueda |
| ![Un camión de bomberos con escalera](fotos/bomberos.jpg)<br>Camiones | ![Un Hispano-Suiza H6 descapotable](fotos/hispano.jpg)<br>Clásicos |
| ![Una ambulancia del SAMU 061](fotos/ambulancia.jpg)<br>Servicios | ![Un patinete eléctrico](fotos/patinete.jpg)<br>Patinetes |

## Abrirlo

Hace falta [Rust](https://rustup.rs). En Linux, también las [dependencias de Bevy](https://github.com/bevyengine/bevy/blob/main/docs/linux_dependencies.md).

```bash
git clone https://github.com/NicoRuedaA/car-editor
cd car-editor
./abrir.sh
```

La descarga son unos 630 MB, casi todo coches, y en disco ocupa unos 2,7 GB. La primera vez tarda varios minutos en prepararse. Después abre en segundos, con el último coche que estuviste probando.

Los coches van en `listos/`, una carpeta por coche. Para usar los de una copia de Open City, sin moverlos:

```bash
CAR_EDITOR_DIR=/ruta/a/open-city/coches ./abrir.sh
```

## Añadir vehículos de la comunidad

La colección [Vehículos de Albacete](https://github.com/rubmoyanop/vehiculos-albacete) reúne once modelos originales con licencia CC0 1.0, entre ellos el autobús urbano de la línea B, el compacto Cuarzo 04 y la furgoneta La Quince D.

Descarga el ZIP del vehículo que quieras, descomprime la carpeta en `listos/` y vuelve a abrir el editor. Por ejemplo, la ficha del autobús debe quedar en `listos/ab_bus/ficha.toml`.

## Qué se ve

- **Izquierda:** los coches, con foto, buscador y filtro por clase. Los que tienen cambios sin guardar llevan un punto amarillo.
- **Derecha:** lo que se puede cambiar, en cinco pestañas.
- **Abajo:** velocidad, marcha, nitro y dos gráficas con lo que ha hecho el coche en los últimos 15 segundos.

| Pestaña | Para qué |
| :--- | :--- |
| Conducción | Motor, frenos, agarre, peso, suspensión y ruedas. Se nota al momento, sin parar el coche |
| Ficha | Nombre, clase, etiquetas, frecuencia, colores y postura del conductor |
| Modelo | Los tres niveles de detalle, las piezas, las medidas y la vuelta por Blender |
| Ensayos | El coche se conduce solo y mide 0 a 100, 400 metros, frenada y agarre. Compara con la vez anterior |
| Ver | Cámaras, sitios de la explanada, sonido, humo, llamas del nitro, cámara lenta y dibujos encima del coche (caja de choque, suspensión, fuerzas…) |

## Teclas

| Tecla | Qué hace |
| :--- | :--- |
| W S A D o flechas | Conducir |
| Espacio | Freno de mano |
| Mayús | Nitro |
| C | Cámara lenta mientras se pulsa |
| G | Conducción de ciudad (con ayudas) o clásica |
| V | Cambiar de cámara |
| R | Enderezar el coche |
| Inicio | Volver al centro, sin golpes |
| Re Pág y Av Pág | Coche anterior y siguiente |
| P y punto | Pausa, y avanzar un paso |
| M, + y − | Silencio y volumen. Se recuerda para la próxima vez |
| Ctrl+S | Guardar |
| F1 | Esconder los paneles |

El ratón gira la cámara al arrastrar y acerca con la rueda. En la cámara libre, con el botón derecho pulsado, W A S D y Q E la mueven. También vale un mando.

## La explanada

Un kilómetro de lado, con líneas cada 1, 10 y 100 metros. La línea roja va de lado a lado y la azul, de delante atrás. Tiene una recta de 960 m, eslalon, rampas, badenes, suelo irregular, cuestas, esquinas de calle, círculos para girar, y un muro con cajas para chocar. Se va a cada sitio desde la pestaña Ver.

## Qué se guarda y dónde

Nada se escribe hasta pulsar Guardar. Si cierras con cambios pendientes, pregunta.

| Archivo | Qué lleva |
| :--- | :--- |
| `listos/<coche>/ficha.toml` | La ficha y la velocidad punta |
| `listos/<coche>/conduccion.toml` | Los demás ajustes de conducción, solo los que cambian |

El juego los lee al abrirse: si lo tienes abierto, ciérralo y vuelve a abrirlo. Las patrullas no usan `conduccion.toml` en el juego: corren más o menos según las estrellas que lleves.

## Cambiar el dibujo de un coche

1. Pestaña Modelo, «Abrir en Blender». Abre `modelos/<coche>/2_aligerado/<coche>.blend`.
2. Cambia lo que quieras y guarda en Blender.
3. «Rehacer desde Blender». Tarda alrededor de medio minuto y el coche se actualiza solo.

Lo que había antes queda en `copias/<coche>/<fecha>/`. Para volver atrás, copia esos archivos a `listos/<coche>/`. Si algo falla a medias, el coche sigue como estaba.

Hacen falta Blender y [KTX-Software](https://github.com/KhronosGroup/KTX-Software), con su `bin/`, `lib/` y demás en `tools/ktx/`.

## Carpetas

| Carpeta | Qué hay | ¿En git? |
| :--- | :--- | :--- |
| `listos/` | Los coches | Los 200 de la colección, `grupos.toml` y `LEEME.txt`. Los que añadas tú, no |
| `modelos/` | Los `.blend`: `1_original` (como venían) y `2_aligerado` (los que se editan) | No |
| `miniaturas/` | Las fotos de la lista | Las de esos 200 |
| `copias/` | Lo que se sustituye al rehacer un modelo | No |
| `tools/` | Los conversores de Blender | Sí, menos `ktx/` |
| `assets/` | El cielo | Sí |
| `fotos/` | Las de esta guía | Sí |
| `src/`, `tests/` | El programa y sus pruebas | Sí |

## De dónde sale

car-editor se hace dentro de Open City, en [`coches/`](https://github.com/NicoRuedaA/open-city/tree/main/coches), y este repositorio es una copia para usarlo suelto. La ficha (`car_files`), la conducción (`car_driving`) y los efectos (`car_effects`) no están copiados: `cargo` los trae de Open City. Si el juego cambia cómo se conduce un coche, `cargo update -p car_files` lo trae aquí.

## Para programar

- `cargo test --release` pasa las pruebas. Las de `tests/garage.rs` leen la ficha de todos los coches de `listos/`.
- `CE_GUION="coche seat_ibiza; tecla KeyW 3; foto /tmp/a.png"` lo maneja sin manos y sin abrir ventana. Las órdenes están en `src/script.rs`. No suena por los altavoces, salvo con `CE_SONIDO=1`.
- `CE_GUION=miniaturas` rehace las fotos de la lista.

## Créditos

Los 200 vehículos de `listos/` son modelos de **[@NecesitaTu](https://x.com/NecesitaTu)** (X/Twitter), de su colección «Coches 3D». Aquí van adaptados a Open City: aligerados, con tres niveles de detalle y con su ficha de conducción. La `procedencia` de cada ficha dice qué modelo es y de qué año.

## Licencias

- **Código:** MIT o Apache 2.0, a elegir.
- **Cielo** (`assets/materials/polyhaven/`): [Table Mountain 1 (Pure Sky)](https://polyhaven.com/a/table_mountain_1_puresky), de Greg Zaal y Jarod Guest, en Poly Haven. CC0.
- **Coches y sus fotos:** de [@NecesitaTu](https://x.com/NecesitaTu), publicados aquí con su permiso. **No llevan licencia libre** ni entran en la del código: para usarlos en otro sitio hay que pedírselo.
- **Marcas:** los nombres, logotipos y distintivos son de sus dueños, que no tienen relación con este proyecto.
- **Los coches que añadas tú** no entran en git: el `.gitignore` los deja fuera.
