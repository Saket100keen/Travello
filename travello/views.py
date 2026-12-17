from django.shortcuts import render
from .models import Package , Destination

# Create your views here.
def index(request):
    dest1 = Destination()
    dest1.img = "destination-1.jpg"
    dest1.name = "Italy"
    dest1.desc = "A beautiful European country famous for its history, architecture and culture."
    dest1.price = 399.00
    dest1.region = "Europe"

    dest2 = Destination()
    dest2.img = "destination-2.jpg"
    dest2.name = "California"
    dest2.desc = "Explore the beautiful beaches, cities and landscapes of California."
    dest2.price = 599.00
    dest2.region = "North America"

    dest3 = Destination()
    dest3.img = "destination-3.jpg"
    dest3.name = "Japan"
    dest3.desc = "Discover Japanese culture, traditional temples and modern cities."
    dest3.price = 799.00
    dest3.region = "East Asia"

    dest4 = Destination()
    dest4.img = "destination-4.jpg"
    dest4.name = "South Korea"
    dest4.desc = "Experience beautiful palaces, modern cities and Korean culture."
    dest4.price = 699.00
    dest4.region = "East Asia"

    dest5 = Destination()
    dest5.img = "destination-5.jpg"
    dest5.name = "Vietnam"
    dest5.desc = "Explore beautiful landscapes, beaches and traditional Vietnamese culture."
    dest5.price = 499.00
    dest5.region = "Southeast Asia"

    dest6 = Destination()
    dest6.img = "destination-6.jpg"
    dest6.name = "Switzerland"
    dest6.desc = "Enjoy the Alps, beautiful lakes and stunning mountain scenery."
    dest6.price = 899.00
    dest6.region = "Europe"

    dest7 = Destination()
    dest7.img = "destination-7.jpg"
    dest7.name = "Bali"
    dest7.desc = "Discover tropical beaches, beautiful temples and green rice terraces."
    dest7.price = 549.00
    dest7.region = "Southeast Asia"

    dest8 = Destination()
    dest8.img = "destination-8.jpg"
    dest8.name = "Georgia"
    dest8.desc = "Explore historic cities, beautiful mountains and Georgian culture."
    dest8.price = 649.00
    dest8.region = "Europe"

    dest9 = Destination()
    dest9.img = "destination-9.jpg"
    dest9.name = "Malaysia"
    dest9.desc = "Experience Kuala Lumpur, tropical islands and beautiful attractions."
    dest9.price = 599.00
    dest9.region = "Southeast Asia"

    dests = Destination.objects.all()

    north_america = [d for d in dests if d.region == "North America"]
    europe = [d for d in dests if d.region == "Europe"]
    east_asia = [d for d in dests if d.region == "East Asia"]
    southeast_asia = [d for d in dests if d.region == "Southeast Asia"]

    pac1 = Package()
    pac1.img = "packages-1.jpg"
    pac1.name = "Thailand"
    pac1.desc = "A constitutional monarchy in Southeast Asia, bordered by Myanmar, Laos, Cambodia, and Malaysia."
    pac1.price = 121000
    pac1.days = 5
    pac1.prs = 2
    pac1.offer = True

    pac2 = Package()
    pac2.img = "packages-2.jpg"
    pac2.name = "California"
    pac2.desc = "A western U.S. state along the Pacific Ocean, famous for having the largest economy in the country and a population of over 39 million people."
    pac2.price = 161000
    pac2.days = 2
    pac2.prs = 1
    pac2.offer = False

    pac3 = Package()
    pac3.img = "packages-3.jpg"
    pac3.name = "Japan"
    pac3.desc = "An island nation in East Asia consisting of an archipelago of over 14,000 islands, with the four main islands being Honshu, Hokkaido, Kyushu, and Shikoku."
    pac3.price = 181000
    pac3.days = 4
    pac3.prs = 2
    pac3.offer = False

    pac4 = Package()
    pac4.img = "packages-4.jpg"
    pac4.name = "Italy"
    pac4.desc = "A boot-shaped Southern European country known for its rich history, global cultural influence, and Mediterranean coastline."
    pac4.price = 141000
    pac4.days = 3
    pac4.prs = 1
    pac4.offer = False  
 
    pacs = [pac1,pac2,pac3,pac4]

    region_tabs = [("tab-north-america", "North America", north_america),("tab-europe", "Europe", europe),("tab-east-asia", "East Asia", east_asia),("tab-southeast-asia", "Southeast Asia", southeast_asia),]

    return render(request, 'index.html', {'dests': dests, "region_tabs": region_tabs,'pacs': pacs,})
