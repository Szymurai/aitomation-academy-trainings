twój-folder/
├── docker-compose.yml
├── .env                    ← sekrety (nie commituj)
├── .gitignore
├── nginx.conf              ← konfiguracja nginxa
├── n8n-data/               ← config n8n
├── n8n-db-data/            ← baza Postgresa
├── qdrant-data/            ← wektory Qdranta
├── docling-data/           ← cache modeli Doclinga
└── shared/                 ← współdzielona przestrzeń między usługami
    ├── static/             ← pliki serwowane przez nginx
    ├── docling-scratch/    ← wyniki Doclinga (gdy włączysz)
    └── rag-files/          ← przyszłe pliki do RAG
