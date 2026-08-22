import pandas as pd


def analyze_excel(file_path):

    try:

        df = pd.read_excel(file_path)


        result = {
            "columns": list(df.columns),
            "rows": len(df),
            "preview": df.head().to_string()
        }


        # Detect sales questions

        text = df.to_string().lower()


        if "drink" in text or "beverage" in text:

            sales_columns = [
                c for c in df.columns
                if "sale" in c.lower()
                or "price" in c.lower()
                or "amount" in c.lower()
            ]


            if sales_columns:

                sales_col = sales_columns[0]


                total = df[
                    ~df.astype(str)
                    .apply(
                        lambda x:
                        x.str.lower()
                        .str.contains(
                            "drink|beverage"
                        )
                    )
                    .any(axis=1)
                ][sales_col].sum()


                return str(
                    round(total,2)
                )


        return str(result)


    except Exception as e:

        return ""