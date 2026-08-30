import api from "./api";



// ===============================
// COMPANY APIs
// ===============================


export const getCompanies = async()=>{

    const response = await api.get(
        "/companies/"
    );

    return response.data;

};





export const getCompanyById = async(id)=>{


    const response = await api.get(
        `/companies/${id}`
    );


    return response.data;


};






// ===============================
// DOCUMENT APIs
// ===============================


export const getDocuments = async()=>{


    const response = await api.get(
        "/documents/"
    );


    return response.data;


};







// ===============================
// PROCESSING QUEUE APIs
// ===============================


export const getProcessingQueue = async()=>{


    const response = await api.get(
        "/processing-queue/"
    );


    return response.data;


};
export const createCompany = async(companyData)=>{

const response = await api.post(
"/companies/",
companyData
);

return response.data;

};