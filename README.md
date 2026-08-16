<a href="https://github.com/linkml/linkml-project-copier"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-teal.json" alt="Copier Badge" style="max-width:100%;"/></a>

# ossie-linkml

A LinkML metamodel for the [Apache Ossie core metadata
specification](https://github.com/apache/ossie/blob/main/core-spec/spec.md).

## Documentation Website

[https://linnasoft-dev.github.io/ossie-linkml](https://linnasoft-dev.github.io/ossie-linkml)

## Repository Structure

* [docs/](docs/) - mkdocs-managed documentation
  * [elements/](docs/elements/) - generated schema documentation
* [examples/](examples/) - Examples of using the schema
* [project/](project/) - project files (these files are auto-generated, do not edit)
* [src/](src/) - source files (edit these)
  * [ossie_linkml](src/ossie_linkml)
    * [schema/](src/ossie_linkml/schema) -- LinkML schema
      (edit this)
    * [datamodel/](src/ossie_linkml/datamodel) -- generated
      Python datamodel
* [tests/](tests/) - Python tests
  * [data/](tests/data) - Example data

## Developer Tools

There are several pre-defined command-recipes available.
They are written for the command runner [just](https://github.com/casey/just/).
To list all pre-defined commands, run `just` or `just --list`.

## Credits

This project uses the template [linkml-project-copier](https://github.com/linkml/linkml-project-copier).
