import { Navigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

import { normalizeRole } from "../utils/roleUtils";




function ProtectedRoute({

    children,

    role

}){



    const { user } = useAuth();





    // User not logged in

    if(!user){


        return (

            <Navigate to="/login"/>

        );


    }







    // Role checking

    const userRole = normalizeRole(
        user.role
    );


    const requiredRole = normalizeRole(
        role
    );





    if(userRole !== requiredRole){


        return (

            <Navigate to="/login"/>

        );


    }







    return children;



}



export default ProtectedRoute;