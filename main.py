import os

TEXT = 'Last night I held $3,020 and felt rich. Then four "interest-free" installments, my $89 phone bill, and a $16 cake for Ana left me coins and confidence issues.'


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
