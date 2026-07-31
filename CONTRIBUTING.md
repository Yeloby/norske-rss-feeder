# Bidra til Norske RSS-feeder

Takk for at du vil forbedre samlingen.

## Foreslå en ny feed

Åpne et issue med:

- navn på kilden
- direkte adresse til RSS- eller Atom-feeden
- nettstedet feeden tilhører
- foreslått kategori

Kontroller gjerne at feeden åpner uten innlogging og returnerer gyldig XML.

## Rette eller fjerne en feed

Oppgi hvilken feed det gjelder og hvorfor adressen bør endres eller fjernes.
Eksempler er permanent flytting, gjentatte feil eller at kilden er lagt ned.

## Pull requests

1. Opprett en gren fra `main`.
2. Gjør en avgrenset endring i `norske-rss-feeder.opml`.
3. Behold UTF-8-koding og eksisterende mappestruktur.
4. Kjør kvalitetskontrollen:

   ```bash
   python3 scripts/validate_opml.py norske-rss-feeder.opml
   ```

5. Forklar kort hva som er endret og hvorfor.

Ikke legg inn private feeder, adresser med tilgangstoken eller andre
personopplysninger.
