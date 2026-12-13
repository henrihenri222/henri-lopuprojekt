# Maastikubüroo veebileht

## Failistruktuur

```text
.
├── index.html
├── projektid-eestis.html
├── server.py
├── data/ (server creates on first start)
│   └── maastikuburoo.sqlite3
├── css/
│   └── styles.css
├── js/
│   └── main.js
└── images/
    ├── hiiumaa-rand.jpg
    ├── kadrioru-park.jpg
    └── viru-raba.jpg
```

## Käivitamine Codespacesis

1. Ava Codespacesi terminal.
2. Käivita `python3 server.py`.
3. Ava Codespacesi pakutud link pordile 8000.

## Andmebaas

`server.py` kasutab Pythoni standardteeki `sqlite3`. Esimesel käivitamisel loob see `data/maastikuburoo.sqlite3` andmebaasi ning lisab sinna avalehe neli projekti. Server väljastab projektid aadressilt `/api/projects`; avalehe loend ja kaardi tapid loevad sealt samu andmeid.

Andmebaasifail tekib Codespacesis serveri esmakordsel käivitamisel. Eraldi pakette ega API-võtit pole vaja.

## Fotod ja litsentsid

- **Viru raba** — Diego Delso, [delso.photo](https://delso.photo/), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [Wikimedia Commonsi allikas](https://commons.wikimedia.org/wiki/File:Viru_Bog,_Parque_Nacional_Lahemaa,_Estonia,_2012-08-12,_DD_12.JPG).
- **Kadrioru park** — A.Savin, [Free Art License](https://artlibre.org/licence/lal/en/), [Wikimedia Commonsi allikas](https://commons.wikimedia.org/wiki/File:Tallinn_asv2022-04_img24_Kadriorg_Park.jpg).
- **Hiiumaa rand** — Karin Tein, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [Wikimedia Commonsi allikas](https://commons.wikimedia.org/wiki/File:Hiiumaa.JPG).

Fotod kujutavad päris Eesti paiku, mitte ettevõtte projekte. Enne avaldamist jäta fotokrediidid nähtavale ja järgi litsentsitingimusi.

## Kaart

`projektid-eestis.html` kasutab Leafleti teeki ja OpenStreetMapi kaardiplaate. Kaart vajab internetiühendust. Emajõe-Suursoo keskuse marker näitab keskust Kavastus. Viimsi, Tiidu talu ja Vasalemma aida markerid on piirkondlikud lähiasukohad, sest täpseid kinnistuid pole määratud. Täpsed koordinaadid saab lisada, kui need on teada.

## Enne päris kasutust täida

- ettevõtte päris nimi, logo, tutvustus ja meeskond;
- kinnitatud teenuste loetelu;
- päris e-posti aadress, telefon ja asukoht;
- iga nimetatud projekti täpne asukoht ja büroo enda projektifotod.
