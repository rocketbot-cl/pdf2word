# PDF a Word

Este módulo convierte un archivo PDF a un documento de Microsoft Word (`.docx`) mediante GroupDocs Cloud.

## Cómo instalar este módulo

Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:

1. **Manual:** descarga el archivo `.zip` y descomprímelo en la carpeta `modules`. El nombre de la carpeta debe ser `pdf2word`. Si Rocketbot Studio está abierto, actualiza la aplicación para poder utilizar el módulo.
2. **Automática:** en Rocketbot Studio, ve a la sección **Addons**, selecciona **Install Mods**, busca el módulo y presiona **Install**.

## Cómo usar este módulo

Antes de ejecutar el comando, necesitas una cuenta de GroupDocs Cloud y las credenciales de la aplicación:

1. Regístrate o inicia sesión en [GroupDocs Cloud Dashboard](https://dashboard.groupdocs.cloud/).
2. En el dashboard, obtén el **App SID** y el **App Key** de tu aplicación.
3. En Rocketbot Studio, agrega el comando **PDF a Word**.
4. Completa el App SID y el App Key.
5. Selecciona el archivo PDF de entrada.
6. Indica la ruta completa del archivo Word de salida y asegúrate de incluir la extensión `.docx`.
7. Opcionalmente, define el timeout en segundos. Déjalo vacío para usar los valores predeterminados.
8. Ejecuta el comando. El archivo convertido se guardará en la ruta indicada.

El equipo donde se ejecuta Rocketbot debe tener acceso al archivo PDF y conexión a internet para comunicarse con GroupDocs Cloud.

![Comando PDF a Word en Rocketbot Studio](../example/pdf2word.png)

![PDF convertido a Word](../example/pdf2word2.png)

## Descripción de los comandos

### PDF a Word

Convierte el archivo PDF seleccionado y guarda el resultado como un documento Word `.docx`.

| Parámetro | Descripción | Ejemplo |
| --- | --- | --- |
| App SID | Identificador de la aplicación de GroupDocs Cloud. | El App SID de tu aplicación |
| App Key | Clave de la aplicación de GroupDocs Cloud. | El App Key de tu aplicación |
| Archivo PDF | Ruta del archivo PDF que se convertirá. | `C:\Users\User\Desktop\sample.pdf` |
| Ruta donde guardar Archivo Word | Ruta completa y nombre del archivo de salida. Debe terminar en `.docx`. | `C:\Users\User\Desktop\sample.docx` |
| Timeout opcional (segundos) | Tiempo límite para cada solicitud a GroupDocs Cloud. Debe ser mayor que cero. Si se deja vacío, se usan 30 segundos para conectar y hasta 300 segundos para recibir respuesta. | `120` |
