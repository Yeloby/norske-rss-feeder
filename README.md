# Norske RSS-feeder

[![Valider OPML](https://github.com/Yeloby/norske-rss-feeder/actions/workflows/validate-opml.yml/badge.svg)](https://github.com/Yeloby/norske-rss-feeder/actions/workflows/validate-opml.yml)
[![Lisens: CC0 1.0](https://img.shields.io/badge/lisens-CC0%201.0-lightgrey.svg)](./LICENSE)

En kuratert og kategorisert samling av norske RSS-feeder for nyheter,
offentlig informasjon, politikk, kultur og andre samfunnsområder.

Samlingen leveres som én OPML-fil for NetNewsWire og Reeder.

## Kom i gang

1. [Last ned OPML-filen](https://raw.githubusercontent.com/Yeloby/norske-rss-feeder/main/norske-rss-feeder.opml).
2. Åpne importfunksjonen i NetNewsWire eller Reeder.
3. Velg den nedlastede filen.

> [!IMPORTANT]
> Du må bruke **NetNewsWire** eller **Reeder** for å importere denne samlingen.
> OPML-filen er bygget opp med en mappestruktur som disse appene kan bevare.
> Andre RSS-lesere støtter ikke nødvendigvis den nødvendige strukturen.
>
> En full import legger til 589 abonnementer fordelt på 135 mapper. Du kan
> organisere eller fjerne abonnementer i RSS-leseren etter import.

## Nødvendig RSS-leser

| App | Plattform | Merknad |
| --- | --- | --- |
| [NetNewsWire](https://netnewswire.com/) | macOS, iOS og iPadOS | Gratis og åpen kildekode |
| [Reeder](https://reeder.app/) | Apple-enheter | Kommersiell app |

## Innhold

- **589** RSS-abonnementer
- **135** toppnivåmapper
- Kilder innen blant annet nyheter, offentlig forvaltning, politikk, forskning,
  kultur og samfunnsliv
- Ingen kontoopplysninger, personlige synkroniseringsdata eller API-nøkler

Filen er eksportert for bruk i RSS-lesere. Repoet speiler ikke artiklene eller
annet innhold som publiseres av kildene.

## Kvalitetskontroll

Hver endring valideres automatisk med GitHub Actions. Kontrollen bekrefter at:

- filen er gyldig XML med forventet OPML-struktur
- alle abonnementer har navn og en gyldig HTTP(S)-adresse
- feed-adressene er unike
- samlingen inneholder mapper og abonnementer

Kontrollen kan også kjøres lokalt:

```bash
python3 scripts/validate_opml.py norske-rss-feeder.opml
```

## Bidra

Feeder kan flyttes, endres eller forsvinne. Rettelser og forslag til nye
kilder er velkomne. Les [bidragsveiledningen](./CONTRIBUTING.md) før du åpner
et issue eller en pull request.

## Lisens

Selve samlingen er frigitt under [CC0 1.0 Universal](./LICENSE). Innhold som
hentes fra de enkelte RSS-feedene, tilhører de respektive utgiverne.
