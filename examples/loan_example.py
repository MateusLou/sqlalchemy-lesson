from datetime import date
from app.database.database import SessionLocal
from app.models.book_model import BookModel
from app.repositories.loan_repository import LoanRepository
from app.models.loan_model import LoanModel


def main():
    session = SessionLocal()

    try:
        loan_repo = LoanRepository(session)

        # pegar um livro existente
        book = session.query(BookModel).first()

        if not book:
            print("Nenhum livro encontrado!")
            return

        # criar empréstimo
        loan_model = LoanModel(
            book_id=book.id,
            user_name="Mateus",
            loan_date=date.today(),
            returned=False
        )

        loan = loan_repo.add(loan_model)

        print(f"Empréstimo criado: {loan}")

        # listar ativos
        active = loan_repo.get_active_loans()
        print(f"Empréstimos ativos: {active}")

        # devolver
        loan_repo.return_book(loan.id)
        print("Livro devolvido!")

    finally:
        session.close()


if __name__ == "__main__":
    main()