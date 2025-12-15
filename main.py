import dns.resolver

from bot import MessageSender


class EmailDomainChecker:
    recort_type = "MX"

    def __init__(self, emails: str) -> None:
        self.emails: list[str] = emails.split()

    def exec(self) -> None:
        for email in self.emails:
            checked_domain = self.check_mx(email)
            self.write_cheked_domain_to_file(checked_domain)

    def write_cheked_domain_to_file(self, checked_domain_entry: str) -> None:
        with open("checked_domains.txt", "a") as file:
            file.write(checked_domain_entry)

    def check_mx(self, email: str) -> str:
        domain = self.get_domain(email)
        try:
            dns.resolver.resolve(domain, self.recort_type)
        except dns.resolver.NXDOMAIN:
            result = f"{email}: домен отсутсвует\n"
            print(result)
            return result
        except dns.resolver.NoAnswer:
            result = f"{email}: запись отствует или некорректна\n"
            print(result)
            return result
        else:
            result = f"{email}: домен валиден\n"
            print(result)
            return result

    def get_domain(self, email: str) -> str:
        return email.split("@")[1]


if __name__ == "__main__":
    print("Введите несколько email адресов через пробел")
    emails = input()
    EmailDomainChecker(emails).exec()
    MessageSender().exec()
