"""Limpa uma planilha de demandas e gera um resumo."""
import csv
from collections import Counter
from datetime import datetime

ENTRADA = "dados_sujos.csv"
SAIDA = "dados_limpos.csv"
RESUMO = "resumo.txt"

FORMATOS_DE_DATA = ["%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"]
STATUS = {
    "nova": "Nova",
    "em andamento": "Em andamento",
    "concluida": "Concluída",
    "concluída": "Concluída",
}


def limpar_texto(texto):
    """Tira espaços sobrando no começo, no fim e no meio."""
    return " ".join((texto or "").split())


def padronizar_data(texto):
    """Devolve a data como dd/mm/aaaa, ou vazio se não for válida."""
    for formato in FORMATOS_DE_DATA:
        try:
            return datetime.strptime(texto, formato).strftime("%d/%m/%Y")
        except ValueError:
            pass  # não é esse formato, tenta o próximo
    return ""


def limpar_linha(linha):
    """Recebe uma linha suja e devolve a linha padronizada."""
    linha = {coluna: limpar_texto(valor) for coluna, valor in linha.items()}
    titulo = linha["Título"]
    return {
        "Título": titulo[:1].upper() + titulo[1:],
        "Solicitante": linha["Solicitante"].title() or "Não informado",
        "Responsável": linha["Responsável"].title() or "Não informado",
        "Prazo": padronizar_data(linha["Prazo"]),
        "Status": STATUS.get(linha["Status"].lower(), "Não informado"),
    }


def main():
    # utf-8-sig faz o Excel mostrar os acentos corretamente
    with open(ENTRADA, encoding="utf-8-sig", newline="") as arquivo:
        linhas = list(csv.DictReader(arquivo, delimiter=";"))

    limpas = []
    vistas = set()
    sem_titulo = duplicadas = 0

    for linha in linhas:
        nova = limpar_linha(linha)
        if not nova["Título"]:
            sem_titulo += 1
            continue
        # duplicada = mesmo título, solicitante e prazo
        chave = (nova["Título"].lower(), nova["Solicitante"], nova["Prazo"])
        if chave in vistas:
            duplicadas += 1
            continue
        vistas.add(chave)
        limpas.append(nova)

    with open(SAIDA, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=limpas[0].keys(), delimiter=";")
        escritor.writeheader()
        escritor.writerows(limpas)

    sem_prazo = sum(1 for linha in limpas if not linha["Prazo"])
    resumo = [
        f"Linhas lidas: {len(linhas)}",
        f"Removidas sem título: {sem_titulo}",
        f"Removidas duplicadas: {duplicadas}",
        f"Linhas finais: {len(limpas)}",
        f"Sem prazo válido: {sem_prazo}",
        "",
        "Demandas por status:",
    ]
    for status, total in Counter(linha["Status"] for linha in limpas).items():
        resumo.append(f"  {status}: {total}")

    texto = "\n".join(resumo)
    with open(RESUMO, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")
    print(texto)


if __name__ == "__main__":
    main()
