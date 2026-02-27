# 🚀 Django Full-Stack Monitoring Suite

Este projeto demonstra uma infraestrutura completa de monitoramento para uma aplicação Django, utilizando **Docker**, **Prometheus** e **Grafana**. O diferencial deste repositório é a automação: o dashboard do Grafana é provisionado automaticamente via código.

## 🛠 Tecnologias Utilizadas

* **Python/Django**: Aplicação principal.
* **Docker & Docker Compose**: Orquestração de containers.
* **Prometheus**: Coleta de métricas da aplicação.
* **Grafana**: Visualização de dados com dashboards pré-configurados.
* **PostgreSQL**: Banco de dados persistente.
* **Simulador**: Script Python para gerar tráfego e métricas em tempo real.
---
## 🏗 Estrutura do Projeto

```text
docker/
├── projeto-django/      # Código fonte da aplicação e simulador
└── monitoramento/       # Infraestrutura de métricas
    ├── dashboards/      # Arquivos JSON do Grafana
    ├── provisioning/    # Automação do Grafana (Dashboards automáticos)
    └── prometheus.yml   # Configuração de coleta do Prometheus
````

🚀 Como Executar

Certifique-se de ter o Docker e o Docker Compose instalados.

Clone o repositório:
    

    git clone [https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git](https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git)
    cd docker/monitoramento

    Suba a stack completa:
    

    docker-compose up -d
---

Acesse os serviços:

* Django App: http://localhost:8000

* Grafana: http://localhost:3000 (Login padrão: admin / admin)

* Prometheus: http://localhost:9090

---
📊 Diferenciais Técnicos

* Provisionamento Automático: Não é necessário importar o dashboard manualmente. Ao subir o container, o Grafana já lê o arquivo em /monitoramento/dashboards/ e o torna disponível.

* Simulação de Tráfego: Inclui um Dockerfile.simulador que gera atividade constante no Django para que os gráficos do Grafana mostrem dados reais imediatamente.

* Persistência: Volumes configurados para garantir que os dados do banco e as configurações de monitoramento não sejam perdidos ao reiniciar os containers.
---

📸 Preview do Dashboard

<img alt="Captura de tela de 2026-02-27 20-29-57.png" height="800" src="../../../../Imagens/Capturas%20de%20tela/Captura%20de%20tela%20de%202026-02-27%2020-29-57.png" width="600"/>

Desenvolvido por [Seu Nome] - Conecte-se comigo no LinkedIn