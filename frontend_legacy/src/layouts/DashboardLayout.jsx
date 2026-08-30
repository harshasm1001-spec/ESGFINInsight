import Sidebar from "../components/Sidebar";

import Header from "../components/Header";

import "../styles/dashboard.css";



function DashboardLayout({children}){


return(


<div className="dashboard-container">


    {/* LEFT SIDEBAR */}

    <Sidebar />



    {/* MAIN AREA */}

    <div className="dashboard-main">


        {/* TOP HEADER */}

        <Header />



        {/* PAGE CONTENT */}

        <main className="dashboard-content">

            {children}

        </main>



    </div>



</div>


);


}



export default DashboardLayout;