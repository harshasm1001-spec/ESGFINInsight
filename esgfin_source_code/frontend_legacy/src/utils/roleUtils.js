export function normalizeRole(role){


    if(!role){

        return "";

    }



    return role

        .toLowerCase()

        .replace(
            /^\w/,
            (char)=>char.toUpperCase()
        );


}