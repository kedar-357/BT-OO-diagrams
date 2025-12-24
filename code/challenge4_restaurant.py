# challenge4_restaurant.py

class MenuItem:
    def __init__(self, name):
        self.name = name


class CourseCategory:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add_item(self, item):
        self.items.append(item)


class Menu:
    def __init__(self, name):
        self.name = name
        self.course_categories = []

    def add_course_category(self, category):
        self.course_categories.append(category)

    def get_all_items(self):
        items = []
        for category in self.course_categories:
            items.extend(category.items)
        return items


class SpecialMenu(Menu):
    def __init__(self, name):
        super().__init__(name)
        self.discount = 30  # 30% discount


class Branch:
    def __init__(self, location):
        self.location = location
        self.menus = []

    def add_menu(self, menu):
        self.menus.append(menu)


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.branches = []

    def add_branch(self, branch):
        self.branches.append(branch)

    # 1. Total number of menu items
    def total_menu_items(self):
        count = 0
        for branch in self.branches:
            for menu in branch.menus:
                count += len(menu.get_all_items())
        return count

    # 2. List menu items for a particular course category
    def items_by_course_category(self, category_name):
        result = []
        for branch in self.branches:
            for menu in branch.menus:
                for category in menu.course_categories:
                    if category.name == category_name:
                        result.extend([item.name for item in category.items])
        return result

    # 3. List all special discount menus
    def special_discount_menus(self):
        specials = []
        for branch in self.branches:
            for menu in branch.menus:
                if isinstance(menu, SpecialMenu):
                    specials.append(menu.name)
        return specials


# ---------------- DEMO / TEST ----------------

if __name__ == "__main__":
    restaurant = Restaurant("Food Palace")

    branch1 = Branch("Bangalore")
    restaurant.add_branch(branch1)

    main_menu = Menu("Main Menu")
    special_menu = SpecialMenu("Festival Special")

    starters = CourseCategory("Starters")
    starters.add_item(MenuItem("Soup"))
    starters.add_item(MenuItem("Salad"))

    main_course = CourseCategory("Main Course")
    main_course.add_item(MenuItem("Biryani"))
    main_course.add_item(MenuItem("Paneer Curry"))

    desserts = CourseCategory("Desserts")
    desserts.add_item(MenuItem("Ice Cream"))
    desserts.add_item(MenuItem("Gulab Jamun"))

    main_menu.add_course_category(starters)
    main_menu.add_course_category(main_course)
    main_menu.add_course_category(desserts)

    special_menu.add_course_category(starters)
    special_menu.add_course_category(main_course)
    special_menu.add_course_category(desserts)

    branch1.add_menu(main_menu)
    branch1.add_menu(special_menu)

    print("Total menu items:", restaurant.total_menu_items())
    print(
        "Items in Main Course:",
        restaurant.items_by_course_category("Main Course")
    )
    print(
        "Special Discount Menus:",
        restaurant.special_discount_menus()
    )
