def show_menu():
    print("\n" + "="*45)
    print("💻 DIU Software Engineering (SWE) Assistant")
    print("="*45)
    print("1. Software Development Life Cycle (SDLC) কী?")
    print("2. প্রথম সেমিস্টারের C Programming বেসিক")
    print("3. Software Engineer হতে কী কী স্কিল লাগে?")
    print("4. জরুরি Git ও GitHub কমান্ড লিস্ট")
    print("5. বের হয়ে যান (Exit)")
    print("="*45)

while True:
    show_menu()
    choice = input("আপনার পছন্দের নম্বরটি লিখুন (1-5): ")

    if choice == '1':
        print("\n📌 SDLC (Software Development Life Cycle):")
        print("সফটওয়্যার তৈরির শুরু থেকে শেষ পর্যন্ত ধাপগুলোকে SDLC বলে।")
        print("প্রধান ৬টি ধাপ: 1. Planning -> 2. Analysis -> 3. Design -> 4. Coding -> 5. Testing -> 6. Maintenance.")
    
    elif choice == '2':
        print("\n📌 C Programming বেসিক (1st Semester):")
        print("সবচেয়ে ছোট C প্রোগ্রাম:")
        print('#include <stdio.h>\nint main() {\n    printf("Hello DIU SWE!");\n    return 0;\n}')
    
    elif choice == '3':
        print("\n📌 SWE কোর স্কিলস:")
        print("- Programming: C, C++, Java, Python")
        print("- Problem Solving: Data Structures & Algorithms")
        print("- Version Control: Git & GitHub")
        print("- Web/App Dev: HTML, CSS, JS, Database (SQL)")

    elif choice == '4':
        print("\n📌 জরুরি Git কমান্ড:")
        print("- git init (নতুন রিপোজিটরি শুরু)")
        print("- git add . (সব ফাইল যুক্ত করা)")
        print("- git commit -m 'message' (পরিবর্তন সেভ করা)")
        print("- git push (GitHub-এ আপলোড করা)")

    elif choice == '5':
        print("\nশুভকামনা! কোডিং ও সফটওয়্যার ইঞ্জিনিয়ারিং যাত্রা সফল হোক।")
        break
    else:
        print("\n❌ ভুল নম্বর দিয়েছেন! দয়া করে 1 থেকে 5 এর মধ্যে লিখুন।")
