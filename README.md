# Manual de usuario de FMD Online

## Contenidos

Este repositorio contiene las fuentes (en markdown) del manual de FMD Online.
Los cambios en este repositorio actualizan automáticamente la versión publicada.

Los contenidos a modificar están en el directorio `/docs`.


## Edición local

Para poder lanzar un servidor local y que se vaya autogenerando según se escriba en local, se puede lanzar `mkdocs` directamente via Docker.

```
 docker run --rm -it -p 8000:8000 -v ${PWD}:/docs gailen/mkdocs-fmd
 ```

## Versión italiana

Los contenidos italianos se encuentran en `docs/it/`. Su navegación está definida en
`mkdocs.yml` y `cinfa-mkdocs.yml` y se limita a activación y avisos WhatsApp. El hook
`hooks/italian_scope.py` evita que las páginas sin traducción se publiquen en italiano,
sin modificar el comportamiento de sustitución de contenidos de los idiomas existentes.
Las capturas italianas están anonimizadas; las capturas de escritorio son referencias
castellanas. No publicar los originales de las capturas del móvil.
