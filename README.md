# CS-340

CS 340 Portfolio Reflection
How do you write programs that are maintainable, readable, and adaptable?

I write programs that are maintainable, readable, and adaptable by organizing code into separate modules, using meaningful variable and function names, and including comments where necessary to explain the purpose of the code. In this course, the best example of this was the CRUD Python module I created in Project One. By separating the database operations into a single reusable class, I was able to keep the dashboard code in Project Two much cleaner and easier to understand. The dashboard only needed to call the CRUD methods instead of repeatedly writing database connection and query logic.

The main advantage of this design was reusability. Once the CRUD module was complete, it could be used in multiple projects that require access to the MongoDB database. In the future, I could reuse this same module in other web applications, desktop applications, or data analysis projects that need create, read, update, and delete functionality with MongoDB.

How do you approach a problem as a computer scientist?

I approach problems by breaking them into smaller pieces and solving one requirement at a time. For the Grazioso Salvare project, I first focused on building and testing the MongoDB database and CRUD operations. Once the database functionality was working, I focused on building the dashboard components and then connected the dashboard to the database using callbacks and queries.

This project was different from many previous assignments because it required combining several technologies together instead of solving a single programming problem. I had to consider database design, user interface design, data visualization, and application structure at the same time. In future projects, I will continue using this approach of building small, testable components before integrating them into a larger system.

What do computer scientists do, and why does it matter?

Computer scientists design and develop systems that allow organizations to store, process, and analyze information efficiently. Their work matters because it helps businesses make better decisions and automate tasks that would otherwise take a significant amount of time and effort.

The work completed in this project would help an organization like Grazioso Salvare identify animals that meet specific rescue-training criteria quickly and accurately. Instead of manually searching through thousands of records, users can apply filters, view charts, and examine animal locations through an interactive dashboard. This improves efficiency, reduces errors, and allows the organization to focus more of its time and resources on training and rescue efforts.
