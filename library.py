import re
class Library:
  def __init__(self,filename="book.txt"):
    self.filename=filename

  def create_backup(self):
    import shutil
    backup_file = self.filename.replace(".txt", "_backup.txt")
    shutil.copy(self.filename, backup_file)
    print(f" Backup created as: {backup_file}")

  def add_book(self):
    print("Welcome To The Book Library")
    while True:
      title=input("Enter title: ").strip()
      if title.replace(" ","").isalpha():
        break
      else:
        print("Invalid input!Title should only contain alphabets")

    while True:
      author=input("Enter author name: ").strip()
      if author.replace(" ","").isalpha():
        break
      else:
        print("Invalid input!Author should only contain alphabets")

    while True:
      year=input("Enter year: ").strip()
      if year.isdigit():
        break
      else:
        print("Invalid input!Year should only contain numbers")

    with open(self.filename,"a",encoding="UTF-8") as f:
      f.write(f"Title:{title}\n")
      f.write(f"Author:{author}\n")
      f.write(f"Year:{year}\n")
      f.write("---------------------------\n")
  def search_book(self,field):
    try:
      with open(self.filename,"r",encoding="UTF-8") as f:
        lines=f.readlines()
    except FileNotFoundError:
      print("No file found")
      return
    value=input(f"Enter the {field.lower()} to search book: ").strip()
    pattern=rf"^{re.escape(field)}:\s*{re.escape(value)}$"
    block=[]
    found=False
    for line in lines:
      if line.strip()=="---------------------------":
        if any(re.match(pattern, l.strip(), re.IGNORECASE) for l in block):
          print("".join(block)) 
          print("---------------------------")
          found=True
        block=[]
      else:
        block.append(line)
      
    if block:
      if any(re.match(pattern, l.strip(), re.IGNORECASE) for l in block):
        print("\n".join(block))
        print("---------------------------")
        found=True
  
    if not found:
      print(f"No book found with that {field.lower()}")
  def delete_book(self,field):
    try:
      with open(self.filename,"r",encoding="UTF-8") as f:
        lines=f.readlines()
    except FileNotFoundError:
      print("No file found")
      return
    value=input(f"Enter the {field.lower()} to delete book: ").strip()
    new_lines,block=[],[]
    pattern = rf"^{re.escape(field)}:\s*{re.escape(value)}"
    found_any=False
    for line in lines:
      if line.strip()=="---------------------------":
        if any(re.search(pattern, l, re.IGNORECASE) for l in block):
          print("\nMatched Book Record:")
          print("".join(block))
          confirm=input("Do you want to delete this (yes/no): ")
          if confirm == "yes":
            self.create_backup()
            found_any=True
            
          else:
            new_lines.extend(block + ["---------------------------\n"])
        else:
          new_lines.extend(block + ["---------------------------\n"])
        block=[]
      else:
        block.append(line)

    if found_any:
      with open(self.filename,"w",encoding="UTF-8") as f:
        f.writelines(new_lines)
      print("Book deleted successfully")
    else:
      print(f"No book found with that {field.lower()}")
          
  def edit_book(self,field):
    try:
      with open(self.filename,"r",encoding="UTF-8") as f:
        lines=f.readlines()
    except FileNotFoundError:
      print("No file found")
      return
    value=input(f"Enter the {field.lower()} to edit book: ").strip()
    pattern=rf"^{re.escape(field)}:\s*{re.escape(value)}"
    new_lines,block=[],[]
    found_any=False
    for line in lines:
      if line.strip()== "---------------------------":
        if any(re.search(pattern, l, re.IGNORECASE) for l in block):
          print("\nBook Record Match:")
          print("".join(block))
          confirm=input("Do you want to edit this (yes/no): ").strip()
          if confirm == "yes":
            self.create_backup()
            found_any=True
            while True:
              title=input("Enter title: ").strip()
              if title.replace(" ","").isalpha():
                break
              else:
                print("Invalid input!Title should only contain alphabets")

            while True:
              author=input("Enter author name: ").strip()
              if author.replace(" ","").isalpha():
                break
              else:
                print("Invalid input!Author should only contain alphabets")

            while True:
              year=input("Enter year: ").strip()
              if year.isdigit():
                break
              else:
                print("Invalid input!Year should only contain numbers")
            new_lines.append(f"Title:{title}\n")
            new_lines.append(f"Author:{author}\n")
            new_lines.append(f"Year:{year}\n")
            new_lines.append("---------------------------\n")
          else:
            new_lines.extend(block + ["---------------------------\n"])
        else:
          new_lines.extend(block + ["---------------------------\n"])
        block=[]
      else:
        block.append(line)

    if found_any:
      with open(self.filename,"w",encoding="UTF-8") as f:
        f.writelines(new_lines)
      print("✅Book updated successfully")
    else:
      print(f"No book found with that {field.lower()}")
  def view_all_titles(self):
    try:
      with open(self.filename,"r",encoding="UTF-8") as f:
        lines=f.readlines()
    except FileNotFoundError:
      print("No file found")
      return
    titles=[line.strip().replace("Title:", "") for line in lines if line.startswith("Title:")]
    if titles:
      print("All Titles:")
      for idx,title in enumerate (titles,1):
        print(f"{idx}.{title}")
    else:
      print("No title found")
  def view_all_books(self):
    try:
      with open(self.filename,"r",encoding="UTF-8") as f:
        lines=f.readlines()
    except FileNotFoundError:
      print("No file found")
    block=[]
    found=False
    task_num=1
    for line in lines:
      if line.strip()=="---------------------------":
        if block:
          print(f"\nBook{task_num}:")
          print("".join(block))
          found=True
          task_num+=1
        block=[]
      else:
        block.append(line)
    if not found:
      print("No book found")
  def menu(self):
    print("\n1.➕ Add a new book")
    print("2. 🔍 Search book")
    print("3. ❌ Delete book")
    print("4. ✏️ Edit book")
    print("5. 📖 View all titles")
    print("6. 📚 View all books (detailed)")
    print("7. 🚪 Exit")
    print()
if __name__ == "__main__":
  obj=Library()
  while True:
    obj.menu()
    choice=input("Enter your choice(1-7): ").strip()
    print()
    if choice == "1":
      obj.add_book()
    elif choice == "2":
      field=input("Search by (title/author/year): ").capitalize()
      if field in["Title","Author","Year"]:
        obj.search_book(field)
      else:
        print("Invalid field!Please enter valid field (title/author/year)")
    elif choice == "3":
      field=input("Delete by (title/author/year): ").capitalize()
      if field in["Title","Author","Year"]:
        obj.delete_book(field)
      else:
        print("Invalid field!Please enter valid field (title/author/year)")
    elif choice == "4":
      field=input("Edit by (title/author/year): ").capitalize()
      if field in["Title","Author","Year"]:
        obj.edit_book(field)
      else:
        print("Invalid field!Please enter valid field (title/author/year)")
    elif choice == "5":
      obj.view_all_titles()
    elif choice == "6":
      obj.view_all_books()
    elif choice == "7":
      break