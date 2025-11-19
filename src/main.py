import os
import re



"""
    This project takes a markdown file and output a html file.
    It covers tags like 
    - Headers
    - Bold
    - Italic
    - Lists
    - code
"""


H_MAP: list[str] = []

def Read_From_File(filename: str) -> list[str]:

    _,tag = os.path.splitext(filename)

    if tag != ".md":
        raise TypeError("File must be markdown")
    with open(filename, "r") as file:
        return file.readlines()

def Represent_Headers(head_tag: str,line:str):
    if line.startswith(head_tag):
        extracted_sentence = line[len(head_tag):].strip()
        extracted_sentence = Process_Line(extracted_sentence)
        html = f"<h{len(head_tag)}>{extracted_sentence}</h{len(head_tag)}>"
        if head_tag not in H_MAP:
            H_MAP.append("")
        H_MAP.append(html)


def Process_File(lines: list[str]) -> None:
    for line in lines:
        if line.startswith("###"):
            Represent_Headers("###", line)
        elif line.startswith("##"):
            Represent_Headers("##", line)
        elif line.startswith("#"):
            Represent_Headers("#", line)
        elif line.strip():
            line = Process_Line(line)
            if "" not in H_MAP:
                H_MAP.append("")
            H_MAP.append(line)

def Process_Line(line: str) -> str:
    line = re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",line)
    line = re.sub(r"\*(.+?)\*",r"<em>\1</em>",line)
    line = re.sub(r"```([\s\S]+?)```", r"<pre><code>\1</code></pre>", line)
    line = re.sub(r"`(.+?)`", r"<code>\1</code>", line)

    if Represent_List(line) != "":
        line = Represent_List(line)
    return line

def Represent_List(line: str) -> str:
    html_lines = []
    in_ul: bool = False
    in_ol: bool = False
    if line.startswith("-"):
        title = line.split("-")[1].rstrip()
        html_lines.append(f"<h2>{title}</h2>")

    if re.match(r"^\s*[.]\s+", line):
        if not in_ul:
            html_lines.append("<ul>")
        content = line.lstrip(". ").strip()
        html_lines.append(f"<li>{content}</li>")
        in_ul = True
    elif re.match(r"^\s*\d+\.\s+", line):
        if not in_ol:
            html_lines.append("<ol>")
        content = re.sub(r"^\d+\.\s+", "", line).strip()
        html_lines.append(f"<li>{content}</li>")
        in_ol = True

    if in_ul:
        html_lines.append("</ul>")
    if in_ol:
        html_lines.append("</ol>")
    return "".join(html_lines)

def Write_To_Html(lines: list[str], filename: str) -> None:
    html_page = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head></head>
            <body>
                {" ".join(lines)}
            </body>
        </html>

    """
    with open(f"{filename}", "w") as file:
        success = file.write(html_page)
        if success:
            print(f"Successfully wrote to {filename}")
        else:
            print(f"Failed to write to {filename}")
def main() -> None:
    global H_MAP
    Process_File(Read_From_File("sample.md"))

    Write_To_Html(H_MAP, "sample.html")

if __name__ == '__main__':
    main()