from flask import Flask, render_template, request, redirect

app = Flask(__name__)

cart = []

products = [

{
"name":"Tomato",
"image":"tomato1.jpg",
"price":15,
"display_price":"₹15 / 500g",
"old":"₹20"
},

{
"name":"Potato",
"image":"potato1.jpg",
"price":22,
"display_price":"₹22 / 1kg",
"old":"₹30"
},

{
"name":"Strawberry",
"image":"strawberry1.jpg",
"price":130,
"display_price":"₹130 / 500g",
"old":"₹180"
},

{
"name":"Onion",
"image":"onion1.jpg",
"price":30,
"display_price":"₹30 / kg",
"old":"₹40"
},

{
"name":"Lady Finger",
"image":"ladyfinger1.jpg",
"price":40,
"display_price":"₹40 / kg",
"old":"₹50"
},

{
"name":"Cauliflower",
"image":"cauliflower1.jpg",
"price":45,
"display_price":"₹45 / piece",
"old":"₹60"
},

{
"name":"Jamun",
"image":"jamun1.jpg",
"price":90,
"display_price":"₹90 / 500g",
"old":"₹110"
}

]


@app.route('/')
def home():

    search = request.args.get("search", "").lower()

    if search:

        filtered = []

        for p in products:

            if search in p["name"].lower():

                filtered.append(p)

    else:

        filtered = products


    return render_template(

        "index.html",

        products=filtered,

        count=len(cart)

    )


@app.route('/add/<name>')
def add(name):

    for p in products:

        if p["name"] == name:

            cart.append(p)

            break

    return redirect('/')


@app.route('/cart')
def show_cart():

    total = 0

    for item in cart:

        total += item["price"]


    return render_template(

        "cart.html",

        cart=cart,

        total=total

    )


@app.route('/checkout')
def checkout():

    return render_template(

        "checkout.html"

    )


@app.route('/success')
def success():

    cart.clear()

    return render_template(

        "success.html"

    )


if __name__ == "__main__":

    app.run(debug=True)