import pandas as pd
import os


def load_leads(file_path):
    ext = os.path.splitext(file_path)[-1].lower()
    try:
        if ext == '.csv':
            df = pd.read_csv(file_path)
        elif ext in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Непідтримуваний формат файлу: {ext}")

        for col in ['phone', 'phone_source', 'status']:
            if col not in df.columns:
                df[col] = ""
            df[col] = df[col].astype(object)

        return df
    except Exception as e:
        print(f"Помилка при завантаженні файлу: {e}")
        return None


def save_results(df, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)