import { useEffect, useState } from "react";

import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import DataTable from "../../components/DataTable";


import {

getCompanies,

createCompany

} from "../../services/adminService";







function CompanyManagement(){



const [companies,setCompanies]=useState([]);

const [filteredCompanies,setFilteredCompanies]=useState([]);


const [loading,setLoading]=useState(true);


const [error,setError]=useState("");

const [message,setMessage]=useState("");


const [search,setSearch]=useState("");





const [form,setForm]=useState({

company_name:"",

cin:"",

sector:"",

industry:"",

website:"",

email:"",

phone:"",

headquarters:"",

state:"",

country:"India",

financial_year:"2024-25"

});








useEffect(()=>{


loadCompanies();


},[]);








const loadCompanies=async()=>{


try{


const data = await getCompanies();


setCompanies(data || []);

setFilteredCompanies(data || []);



}

catch(err){


console.log(err);


setError(
"Unable to load companies"
);


}

finally{


setLoading(false);


}



};









const handleSearch=(value)=>{


setSearch(value);



const result = companies.filter(

(company)=>

company.company_name

?.toLowerCase()

.includes(

value.toLowerCase()

)

);



setFilteredCompanies(result);



};









const handleChange=(e)=>{


setForm({

...form,

[e.target.name]:e.target.value

});


};









const addCompany=async()=>{


try{


await createCompany(form);



setMessage(

"Company created successfully"

);



setForm({

company_name:"",

cin:"",

sector:"",

industry:"",

website:"",

email:"",

phone:"",

headquarters:"",

state:"",

country:"India",

financial_year:"2024-25"

});



loadCompanies();



}

catch(error){


console.log(error);


setMessage(

"Unable to create company"

);


}



};











if(loading){


return(

<DashboardLayout>

<h2>

Loading companies...

</h2>

</DashboardLayout>

);


}











return(


<DashboardLayout>





<h1>

Company Management

</h1>




<p>

Create and manage manufacturing companies

</p>











<ChartCard title="Add New Company">






<input

name="company_name"

placeholder="Company Name"

value={form.company_name}

onChange={handleChange}

/>





<input

name="cin"

placeholder="CIN"

value={form.cin}

onChange={handleChange}

/>






<input

name="sector"

placeholder="Sector"

value={form.sector}

onChange={handleChange}

/>







<input

name="industry"

placeholder="Industry"

value={form.industry}

onChange={handleChange}

/>








<input

name="website"

placeholder="Website"

value={form.website}

onChange={handleChange}

/>







<input

name="email"

placeholder="Email"

value={form.email}

onChange={handleChange}

/>







<input

name="phone"

placeholder="Phone"

value={form.phone}

onChange={handleChange}

/>







<input

name="headquarters"

placeholder="Headquarters"

value={form.headquarters}

onChange={handleChange}

/>







<input

name="state"

placeholder="State"

value={form.state}

onChange={handleChange}

/>







<button

className="primary-btn"

onClick={addCompany}

>

Create Company

</button>





{

message &&

<p>

{message}

</p>

}



</ChartCard>















{

error &&

<p className="error">

{error}

</p>

}









<ChartCard title="Registered Companies">






<input

type="text"

placeholder="Search company..."

value={search}

onChange={(e)=>

handleSearch(e.target.value)

}

/>









<DataTable


columns={[


{

label:"Company Name",

key:"company_name"

},


{

label:"Sector",

key:"sector"

},


{

label:"Industry",

key:"industry"

},


{

label:"Status",

key:"status"

}


]}


data={filteredCompanies}


/>









</ChartCard>








</DashboardLayout>



);


}




export default CompanyManagement;