



# Pdf2Word
  
Convert a PDF to Word  

*Read this in other languages: [English](Manual_pdf2word.md), [Português](Manual_pdf2word.pr.md), [Español](Manual_pdf2word.es.md)*
  
![banner](imgs/Banner_pdf2word.png o jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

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
5. Selecciona 
el archivo PDF de entrada.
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
| 
## Description of the commands

### PDF to Word
  
PDF to Word
|Parameters|Description|example|
| --- | --- | --- |
|App SID||95c04gf63-ea54-4b32-9c26-5dsd7b5218cq|
|App Key||6e8f59b4401b3677879d049ahjcbfe4327d2|
|PDF File||C:\Users\User\Desktop\sample.pdf|
|Path to save Word file||C:\Users\User\Desktop\sample.docx|
|Optional timeout (seconds)|Optional timeout for each request. Leave blank to use the default values.|seconds|
  
![pdf2word](example\pdf2word.png)