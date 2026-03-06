## expense Tracker CLI Tool

A basic expense tracker application that store expenses into a csv file.

Project is dependency free (including the tests) and its build with python version 3.13

Example usage 

- Getting help 

(on Windows)
```bash
python main.py -h
```

(on Linux/macOS)
```bash
python3 main.py -h
```

- Adding expense

(on Windows)
```bash
python main.py add --description "<expense_description>" --amount
```

(on Linux/macOS)
```bash
python3 main.py add --description "<expense_description>" --amount
```


- Updating expense by field

(on Windows)
```bash
python main.py update --id <expense_id> --field {"description", "amount"} --value <new_value>
```

(on Linux/macOS)
```bash
python3 main.py update --id <expense_id> --field {"description", "amount"} --value <new_value>
```

- List expenses

(on Windows)
```bash
python main.py list
```

(on Linux/macOS)
```bash
python3 main.py list
```

- Summary expenses

(on Windows)
```bash
python main.py summary
```

(on Linux/macOS)
```bash
python3 main.py summary
```

- Summary expenses by month

(on Windows)
```bash
python main.py summary --month <month_number>
```

(on Linux/macOS)
```bash
python3 main.py summary --month <month_number>
```

- Deleting expenses

(on Windows)
```bash
python main.py delete <expense_id>
```

(on Linux/macOS)
```bash
python3 main.py delete <expense_id>
```

- To run the tests go to projects root directory and type the following command in your terminal

(on Windows)

```bash
python -m unittest discover tests
```

(on Linux/macOS)

```bash
python3 -m unittest discover tests
```