import {
    createContext,
    useContext,
    useState
} from "react";


import {
    normalizeRole
} from "../utils/roleUtils";



const AuthContext = createContext();




export function AuthProvider({children}){


    const storedUser =
        localStorage.getItem("user");



    const [user,setUser] = useState(

        storedUser
        ?
        JSON.parse(storedUser)
        :
        null

    );





    const login = (data)=>{


        const cleanRole =
            normalizeRole(
                data.role
            );



        const userData = {


            role: cleanRole,


            token:
            data.access_token


        };



        localStorage.setItem(

            "token",

            data.access_token

        );



        localStorage.setItem(

            "user",

            JSON.stringify(userData)

        );



        setUser(userData);


    };







    const logout = ()=>{


        localStorage.removeItem(
            "token"
        );


        localStorage.removeItem(
            "user"
        );


        setUser(null);


    };







    return(


        <AuthContext.Provider

            value={{

                user,

                login,

                logout,

                isAuthenticated:
                Boolean(user)

            }}

        >


            {children}


        </AuthContext.Provider>


    );


}







export function useAuth(){


    return useContext(
        AuthContext
    );


}