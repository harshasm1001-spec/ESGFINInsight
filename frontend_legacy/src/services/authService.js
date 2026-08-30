import api from "./api";




// REGISTER USER

export async function registerUser(
    userData
){


    const response = await api.post(

        "/auth/register",

        userData

    );


    return response.data;


}






// LOGIN USER

export async function loginUser(

    email,

    password

){


    const response = await api.post(

        "/auth/login",

        {


            email,

            password


        }

    );



    return response.data;


}






// GET CURRENT USER

export async function getCurrentUser(){


    const response = await api.get(

        "/me"

    );


    return response.data;


}






// LOGOUT

export async function logoutUser(){


    const response = await api.post(

        "/auth/logout"

    );


    return response.data;


}