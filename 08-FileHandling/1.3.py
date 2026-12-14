


# Position
job_title = 'Software Engineer'

def read_from_file(name):
    with open(name) as file:
        file_n = file.read()
    return file_n
file_name = read_from_file('it_company.csv')
file_lines = file_name.splitlines()

count = 1
for line in file_lines:
    if job_title in line:
        print(f"{count}, {line}")
        count += 1
