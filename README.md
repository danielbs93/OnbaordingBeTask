
## PaaS - Pokemon as a Service

### Practical Part

Build an API service (using python and flask), by the following specifications.

1. ##### "Create a new Pokemon" endpoint -
    - Gets a JSON object of a Pokemon
    - Validates the input
    - Index it in ElasticSearch

   Here are 2 examples of Pokemon objects:

    ```// Possible pokemon types are : ["ELECTRIC", "GROUND", "FIRE", "WATER", "WIND", "PSYCHIC", "GRASS"]```
   
    ````
    {
       "pokadex_id": 25,
       "name": "Pikachu",
       "nickname": "Baruh Ha Gever",
       "level": 60,
       "type": "ELECTRIC",
       "skills": [
           "Tail Whip",
           "Thunder Shock",
           "Growl",
           "Play Nice",
           "Quick Attack",
           "Electro Ball",
           "Thunder Wave"
       ]
    }
    {
        "pokadex_id": 1,
        "name": "Bulbasaur",
        "nickname": "Gavrial",
        "level": 20,
        "type": "GRASS",
        "skills": [
            "Tackle",
            "Growl",
            "Vine Whip",
            "Poison Powder",
            "Sleep Powder",
            "Take Down",
            "Razor Leaf",
            "Growth"
        ]
    }
    ````

2. ##### "Auto-complete" endpoint
    - This end point will get a simple query-string argument (like: "gr")
    - Will return the Pokemon objects that one of their TEXT fields contains (as a prefix of a word) our query-string-argument
    - Implement some **simple caching** for those search API
    
    **NOTICE** - Pokemon's TEXT fields can change often (tomorrow we will add evolve_to field). Design your solution, knowing that our autocomplete should support those new fields as well!
    
    Examples (assuming the Pokemon example in the previous section were indexed)
    ```
    // GET /api/autocomplete/pik
    [
        {
            "pokadex_id": 25,
            "name": "Pikachu",
            "nickname": "Baruh Ha Gever",
            "level": 60,
            "type": "ELECTRIC",
            "skills": [
                "Tail Whip",
                "Thunder Shock",
                "Growl",
                "Play Nice",
                "Quick Attack",
                "Electro Ball",
                "Thunder Wave"
            ]
        }
    ]
   ```
    ```
    // GET /api/autocomplete/grow
    [
        {
            "pokadex_id": 25,
            "name": "Pikachu",
            "nickname": "Baruh Ha Gever",
            "level": 60,
            "type": "ELECTRIC",
            "skills": [
                "Tail Whip",
                "Thunder Shock",
                "Growl",
                "Play Nice",
                "Quick Attack",
                "Electro Ball",
                "Thunder Wave"
            ]
        },
        {
            "pokadex_id": 1,
            "name": "Bulbasaur",
            "nickname": "Gavrial",
            "level": 20,
            "type": "GRASS",
            "skills": [
                "Tackle",
                "Growl",
                "Vine Whip",
                "Poison Powder",
                "Sleep Powder",
                "Take Down",
                "Razor Leaf",
                "Growth"
            ]
        }
    ]
    ```
   ```
    // GET /api/autocomplete/geve
    [
        {
            "pokadex_id": 25,
            "name": "Pikachu",
            "nickname": "Baruh Ha Gever",
            "level": 60,
            "type": "ELECTRIC",
            "skills": [
                "Tail Whip",
                "Thunder Shock",
                "Growl",
                "Play Nice",
                "Quick Attack",
                "Electro Ball",
                "Thunder Wave"
            ]
        }
    ]
    ```
    ````
    // GET /api/autocomplete/leaf
    [
       {
           "pokadex_id": 1,
           "name": "Bulbasaur",
           "nickname": "Gavrial",
           "level": 20,
           "type": "GRASS",
           "skills": [
               "Tackle",
               "Growl",
               "Vine Whip",
               "Poison Powder",
               "Sleep Powder",
               "Take Down",
               "Razor Leaf",
               "Growth"
           ]
       }
    ]
    ````
3. ##### Extend your API service to manage Pokémon trainers using PostgreSQL and SQLAlchemy.
   1. ###### Trainer Model
      Each trainer will have the following fields:
      * trainer_id: Integer 
      * name: String 
      * home_region: String (one of: "Kanto", "Johto", "Hoenn", "Sinnoh", "Unova", "Kalos", "Alola", "Galar")
      * rank: String (one of: "Rookie", "Intermediate", "Advanced")
   2. ###### Endpoints
      1. Create Trainer Endpoint
         * Method: POST
         * URL: /api/trainers
         * Request Body: JSON object representing a trainer
         * Response: JSON object of the created trainer
      2. Get Trainer Endpoint
         * Method: GET
         * URL: /api/trainers/<trainer_id>
         * Response: JSON object of the requested trainer
      3. Get All Trainers Endpoint
         * Method: GET
         * URL: /api/trainers
         * Response: JSON array of all trainers
4. ##### Catch a Pokemon - Redis Integration
   ###### Catch Pokemon Endpoint
      * Method: POST
      * URL: /api/catch
      * Accepts a JSON object containing *trainer_id* and *pokadex_id*. 
      * Saves the caught Pokémon for the trainer in Redis. 
      * If the Pokémon is already caught by the same trainer, it will not be added again (no duplicates). 
      * If the trainer catches multiple Pokémon, the list will be extended.
      * If the trainer_id or pokadex_id does not exist, return an appropriate error message and status code (400 or 404).
   ###### Example Request:
   ````
   {
       "trainer_id": 1,
       "pokemon_id": 25
   }
   ````
   ###### Example Response (after catching Pikachu):
   ````
   {
       "trainer_id": 1,
       "caught_pokemon": [
         {
         "pokadex_id": 25,
         "name": "Pikachu",
         "nickname": "Baruh Ha Gever",
         "level": 60,
         "type": "ELECTRIC",
         "skills": [
             "Tail Whip",
             "Thunder Shock",
             "Growl",
             "Play Nice",
             "Quick Attack",
             "Electro Ball",
             "Thunder Wave"
         ]
         }
      ]
   }
   ````
   ###### Example Request (catching Bulbasaur next):
   ````
   {
       "trainer_id": 1,
       "pokemon_id": 1
   }
   ````
   ###### Example Response:
   ````
   {
       "trainer_id": 1,
       "caught_pokemon": [
         {
         "pokadex_id": 25,
         "name": "Pikachu",
         "nickname": "Baruh Ha Gever",
         "level": 60,
         "type": "ELECTRIC",
         "skills": [
             "Tail Whip",
             "Thunder Shock",
             "Growl",
             "Play Nice",
             "Quick Attack",
             "Electro Ball",
             "Thunder Wave"
         ]
         },
         {
         "pokadex_id": 1,
         "name": "Bulbasaur",
         "nickname": "Gavrial",
         "level": 20,
         "type": "GRASS",
         "skills": [
            "Tackle",
            "Growl",
            "Vine Whip",
            "Poison Powder",
            "Sleep Powder",
            "Take Down",
            "Razor Leaf",
            "Growth"
         ]
         }
      ]
   }
   ````
5. ##### Improved Autocomplete Caching with Redis
   * When the autocomplete endpoint /api/autocomplete/{query} is called, check Redis for a cached result first.
   * If found, return the cached result. 
   * If not found, perform the search using ElasticSearch, cache the result in Redis, and return it. 
   * Cached autocomplete results should expire after a short period (e.g., 5 minutes), to keep searches fresh as Pokémon data changes.


### Set Up for Code part
Docker engine should be installed on your working environment: https://docs.docker.com/get-docker/

##### Running the system

In the context of DataSenseTask directory, run : ``sudo docker-compose up``

This will creat two containers:
1. elasticsearch - ElasticSearch instance of version 7.16. A new volume is created to store ElasticSearch data. Note that this volume will be created once, at the first system run.  
2. pokemon_app - Flask application instance, running in debug mode. 
Notice that if the content of ``requirements.txt`` or `Dockerfiile` is changes, you have to re-build pokemon_app image using `docker-compose build`
   
   
For ElasticSearch index creation, run : ``recreate_es_index.sh``
It will delete the current index, if exists, and create a new "pokemon" index.

~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*~*