# car-editor

Programa para ver, conducir y ajustar los coches de [Open City](https://github.com/NicoRuedaA/open-city) en una explanada con líneas, sin abrir el juego. Está hecho con Rust y Bevy.

Trae **[617 vehículos](docs/vehiculos.md)**: turismos, deportivos, todoterrenos, furgonetas, campers, camiones, autobuses, ambulancias, patrullas, motos, bicicletas, patinetes, maquinaria de obra, agrícola y de mina, tráileres, coches con remolque y militares. **200 modelos son de [@NecesitaTu](https://x.com/NecesitaTu)**, y se publican con su permiso; **los otros 417, de [Cdevida](https://github.com/Cdevida/vehiculos-3D-espa-a)**, con licencia CC BY 4.0 ([créditos](#créditos)). Para añadir los tuyos: [COCHES.md](https://github.com/NicoRuedaA/open-city/blob/main/docs/COCHES.md).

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

La descarga son unos 1,6 GB, casi todo coches, y en disco ocupa unos 6 GB. La primera vez tarda varios minutos en prepararse. Después abre en segundos, con el último coche que estuviste probando.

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

## Remolques, orugas y gigantes

117 vehículos se salen de lo corriente: tráileres, coches con remolque, autobuses articulados, tractores con apero, palas que se doblan por el medio, máquinas de orugas y volquetes de mina.

- **Lo que se arrastra** sigue la curva de quien tira y se dobla marcha atrás, hasta su tope. También choca.
- **Las orugas** corren, cada lado a su velocidad. Sin gas y con el volante girado, la máquina da la vuelta en el sitio.
- **«Abrir en Blender» y «Rehacer»** cambian solo la parte que lleva el motor.

Cada parte enganchada es otro modelo dentro del coche (`listos/<coche>/remolque1/`…), y `conjunto.json` dice por dónde se une y cuánto se dobla. **Solo funcionan enteros aquí.** Open City aún no lee ese archivo: enseñaría el camión sin su remolque y las orugas vacías. Por eso llevan `frecuencia = 0` y no salen por sus calles.

## Carpetas

| Carpeta | Qué hay | ¿En git? |
| :--- | :--- | :--- |
| `listos/` | Los coches | Los 617 que ya vienen, `grupos.toml` y `LEEME.txt`. Los que añadas tú, no |
| `modelos/` | Los `.blend`: `1_original` (como venían) y `2_aligerado` (los que se editan) | No |
| `miniaturas/` | Las fotos de la lista | Las de esos 617 |
| `copias/` | Lo que se sustituye al rehacer un modelo | No |
| `tools/` | Los conversores de Blender | Sí, menos `ktx/` |
| `assets/` | El cielo, y la lista de materiales del juego | Sí |
| `fotos/` | Las de esta guía | Sí |
| `docs/` | La [lista de vehículos](docs/vehiculos.md), y lo que falta por hacer y por traer | Sí |
| `src/`, `tests/` | El programa y sus pruebas | Sí |
| `ficha/`, `conduccion/`, `efectos/`, `crates/`, `data/` | Lo que comparte con el juego | Sí |

## De dónde sale

car-editor se hace dentro de Open City, en [`coches/`](https://github.com/NicoRuedaA/open-city/tree/main/coches), y este repositorio es una copia para usarlo suelto. `ficha/`, `conduccion/`, `efectos/`, `crates/`, `data/` y `assets/materials/pintados/` también vienen de allí: es lo que comparte con el juego. Los cambios de los tres últimos se hacen allí. Los demás, en cualquiera de los dos: `tools/sincronizar.sh`, de Open City, los iguala.

## Para programar

- `cargo test --release` pasa las pruebas. Las de `tests/garage.rs` leen la ficha de todos los coches de `listos/`.
- `CE_GUION="coche seat_ibiza; tecla KeyW 3; foto /tmp/a.png"` lo maneja sin manos y sin abrir ventana. Las órdenes están en `src/script.rs`. No suena por los altavoces, salvo con `CE_SONIDO=1`.
- `CE_GUION=miniaturas` rehace las fotos de la lista.
- `python3 tools/lista.py` rehace [docs/vehiculos.md](docs/vehiculos.md). Hay que lanzarlo al añadir, quitar o renombrar un coche de los que van en git. Con `--comprobar` solo dice si está al día.

## Créditos

200 vehículos de `listos/` son modelos de **[@NecesitaTu](https://x.com/NecesitaTu)** (X/Twitter), de su colección «Coches 3D». Aquí van adaptados a Open City: aligerados, con tres niveles de detalle y con su ficha de conducción. La `procedencia` de cada ficha dice qué modelo es y de qué año.

Los otros 417 (deportivos modernos, motos, campers, policías autonómicas, taxis, Correos, Mercadona, UME, autobuses, obra, aeropuerto, militares…) salen de **[Vehículos 3D de España](https://github.com/Cdevida/vehiculos-3D-espa-a), por Cdevida, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es)**. Se han modificado: aligerados, con tres niveles de detalle y con su ficha de conducción. Cuáles son se ve en `ESPANA` (`tools/colecciones.py`), en `tools/espana.csv`, en `tools/espana_grandes.csv` y en el `autor` de cada ficha.

Las motos, las bicicletas, los quads y el kart se conducen como los patinetes, cada uno con su peso, su empuje y su agarre. Solo se inclinan en las curvas los de ruedas en línea.

De la misma colección faltan 99 que vuelan, navegan o van por vía: están apuntados en [docs/pendientes.md](docs/pendientes.md), para otro módulo, junto con los límites del programa.

## Licencias

- **Código:** MIT o Apache 2.0, a elegir.
- **Cielo** (`assets/materials/polyhaven/`): [Table Mountain 1 (Pure Sky)](https://polyhaven.com/a/table_mountain_1_puresky), de Greg Zaal y Jarod Guest, en Poly Haven. CC0.
- **Los 200 coches de @NecesitaTu y sus fotos:** de [@NecesitaTu](https://x.com/NecesitaTu), publicados aquí con su permiso. **No llevan licencia libre** ni entran en la del código: para usarlos en otro sitio hay que pedírselo.
- **Los 417 de Cdevida y sus fotos:** CC BY 4.0. Se pueden usar y modificar, también para vender, citando a Cdevida y enlazando [su repositorio](https://github.com/Cdevida/vehiculos-3D-espa-a).
- **Marcas:** los nombres, logotipos y distintivos son de sus dueños, que no tienen relación con este proyecto.
- **Los coches que añadas tú** no entran en git: el `.gitignore` los deja fuera.
