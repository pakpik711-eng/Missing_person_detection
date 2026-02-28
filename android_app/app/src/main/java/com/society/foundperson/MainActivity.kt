package com.society.foundperson

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.location.Location
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.provider.MediaStore
import android.view.View
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import androidx.lifecycle.lifecycleScope
import com.google.android.gms.location.FusedLocationProviderClient
import com.google.android.gms.location.LocationServices
import com.google.android.material.dialog.MaterialAlertDialogBuilder
import com.society.foundperson.api.RetrofitClient
import com.society.foundperson.databinding.ActivityMainBinding
import kotlinx.coroutines.launch
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.MultipartBody
import okhttp3.RequestBody.Companion.asRequestBody
import okhttp3.RequestBody.Companion.toRequestBody
import java.io.File
import java.text.SimpleDateFormat
import java.util.*

class MainActivity : AppCompatActivity() {
    
    private lateinit var binding: ActivityMainBinding
    private lateinit var fusedLocationClient: FusedLocationProviderClient
    
    private var currentPhotoPath: String? = null
    private var currentLatitude: Double = 0.0
    private var currentLongitude: Double = 0.0
    
    private val imagePicker = registerForActivityResult(
        ActivityResultContracts.GetContent()
    ) { uri: Uri? ->
        uri?.let {
            val inputStream = contentResolver.openInputStream(it)
            val bitmap = BitmapFactory.decodeStream(inputStream)
            binding.imagePreview.setImageBitmap(bitmap)
            binding.imagePreview.visibility = View.VISIBLE
            
            // Save to file
            currentPhotoPath = saveImageToFile(bitmap)
        }
    }
    
    private val cameraCapture = registerForActivityResult(
        ActivityResultContracts.TakePicture()
    ) { success ->
        if (success && currentPhotoPath != null) {
            val bitmap = BitmapFactory.decodeFile(currentPhotoPath)
            binding.imagePreview.setImageBitmap(bitmap)
            binding.imagePreview.visibility = View.VISIBLE
        }
    }
    
    private val locationPermissionRequest = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { permissions ->
        when {
            permissions[Manifest.permission.ACCESS_FINE_LOCATION] ?: false -> {
                getLocation()
            }
            permissions[Manifest.permission.ACCESS_COARSE_LOCATION] ?: false -> {
                getLocation()
            }
            else -> {
                Toast.makeText(this, "Location permission required", Toast.LENGTH_SHORT).show()
            }
        }
    }
    
    private val cameraPermissionRequest = registerForActivityResult(
        ActivityResultContracts.RequestPermission(Manifest.permission.CAMERA)
    ) { isGranted ->
        if (isGranted) {
            launchCamera()
        } else {
            Toast.makeText(this, "Camera permission required", Toast.LENGTH_SHORT).show()
        }
    }
    
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)
        
        fusedLocationClient = LocationServices.getFusedLocationProviderClient(this)
        
        setupUI()
    }
    
    private fun setupUI() {
        binding.pickImageBtn.setOnClickListener {
            imagePicker.launch("image/*")
        }
        
        binding.cameraBtn.setOnClickListener {
            if (ContextCompat.checkSelfPermission(
                    this, Manifest.permission.CAMERA
                ) == PackageManager.PERMISSION_GRANTED
            ) {
                launchCamera()
            } else {
                cameraPermissionRequest.launch(Manifest.permission.CAMERA)
            }
        }
        
        binding.getCurrentLocationBtn.setOnClickListener {
            if (ContextCompat.checkSelfPermission(
                    this, Manifest.permission.ACCESS_FINE_LOCATION
                ) == PackageManager.PERMISSION_GRANTED
            ) {
                getLocation()
            } else {
                locationPermissionRequest.launch(
                    arrayOf(
                        Manifest.permission.ACCESS_FINE_LOCATION,
                        Manifest.permission.ACCESS_COARSE_LOCATION
                    )
                )
            }
        }
        
        binding.submitBtn.setOnClickListener {
            submitFoundPerson()
        }
    }
    
    private fun launchCamera() {
        val photoFile = File(
            cacheDir,
            "IMG_${SimpleDateFormat("yyyyMMdd_HHmmss", Locale.US).format(Date())}.jpg"
        )
        currentPhotoPath = photoFile.absolutePath
        val photoUri = FileProvider.getUriForFile(
            this,
            "com.society.foundperson.fileprovider",
            photoFile
        )
        cameraCapture.launch(photoUri)
    }
    
    private fun saveImageToFile(bitmap: Bitmap): String {
        val file = File(
            cacheDir,
            "IMG_${SimpleDateFormat("yyyyMMdd_HHmmss", Locale.US).format(Date())}.jpg"
        )
        file.outputStream().use {
            bitmap.compress(Bitmap.CompressFormat.JPEG, 100, it)
        }
        return file.absolutePath
    }
    
    private fun getLocation() {
        try {
            if (ContextCompat.checkSelfPermission(
                    this, Manifest.permission.ACCESS_FINE_LOCATION
                ) == PackageManager.PERMISSION_GRANTED
            ) {
                fusedLocationClient.lastLocation.addOnSuccessListener { location: Location? ->
                    location?.let {
                        currentLatitude = it.latitude
                        currentLongitude = it.longitude
                        binding.locationText.text =
                            "📍 Lat: ${String.format("%.4f", currentLatitude)}, Lon: ${
                                String.format(
                                    "%.4f",
                                    currentLongitude
                                )
                            }"
                        Toast.makeText(
                            this,
                            "Location updated",
                            Toast.LENGTH_SHORT
                        ).show()
                    } ?: run {
                        Toast.makeText(
                            this,
                            "Location not available",
                            Toast.LENGTH_SHORT
                        ).show()
                    }
                }
            }
        } catch (e: Exception) {
            Toast.makeText(this, "Error: ${e.message}", Toast.LENGTH_SHORT).show()
        }
    }
    
    private fun submitFoundPerson() {
        // Validate inputs
        val name = binding.reporterNameInput.text.toString().trim()
        val contact = binding.reporterContactInput.text.toString().trim()
        val imagePath = currentPhotoPath
        
        when {
            name.isEmpty() -> {
                Toast.makeText(this, "Please enter your name", Toast.LENGTH_SHORT).show()
                return
            }
            contact.isEmpty() -> {
                Toast.makeText(this, "Please enter contact info", Toast.LENGTH_SHORT).show()
                return
            }
            imagePath == null || !File(imagePath).exists() -> {
                Toast.makeText(this, "Please select an image", Toast.LENGTH_SHORT).show()
                return
            }
            currentLatitude == 0.0 || currentLongitude == 0.0 -> {
                Toast.makeText(this, "Please get current location", Toast.LENGTH_SHORT).show()
                return
            }
        }
        
        uploadFoundPerson(name, contact, imagePath)
    }
    
    private fun uploadFoundPerson(
        reporterName: String,
        reporterContact: String,
        imagePath: String
    ) {
        binding.loadingProgressBar.visibility = View.VISIBLE
        binding.submitBtn.isEnabled = false
        
        lifecycleScope.launch {
            try {
                val file = File(imagePath)
                val requestFile = file.asRequestBody("image/jpeg".toMediaType())
                val body = MultipartBody.Part.createFormData("image", file.name, requestFile)
                
                val latBody = currentLatitude.toString().toRequestBody("text/plain".toMediaType())
                val lonBody = currentLongitude.toString().toRequestBody("text/plain".toMediaType())
                val nameBody = reporterName.toRequestBody("text/plain".toMediaType())
                val contactBody = reporterContact.toRequestBody("text/plain".toMediaType())
                
                val apiService = RetrofitClient.getInstance()
                val response = apiService.uploadFoundPerson(body, latBody, lonBody, nameBody, contactBody)
                
                binding.loadingProgressBar.visibility = View.GONE
                binding.submitBtn.isEnabled = true
                
                if (response.isSuccessful) {
                    val result = response.body()
                    if (result != null && result.success) {
                        showSuccessDialog(result)
                    } else {
                        Toast.makeText(
                            this@MainActivity,
                            "Upload failed: ${result?.error}",
                            Toast.LENGTH_LONG
                        ).show()
                    }
                } else {
                    Toast.makeText(
                        this@MainActivity,
                        "Server error: ${response.code()}",
                        Toast.LENGTH_LONG
                    ).show()
                }
            } catch (e: Exception) {
                binding.loadingProgressBar.visibility = View.GONE
                binding.submitBtn.isEnabled = true
                Toast.makeText(
                    this@MainActivity,
                    "Error: ${e.message}",
                    Toast.LENGTH_LONG
                ).show()
                e.printStackTrace()
            }
        }
    }
    
    private fun showSuccessDialog(result: com.society.foundperson.api.UploadResponse) {
        val message = if (result.matches_found > 0) {
            "✅ Success!\n\n${result.matches_found} match(es) found!\n\nMatches have been printed to the server terminal.\n\nContact: ${binding.reporterContactInput.text}"
        } else {
            "✅ Success!\n\nNo matches found in the database.\n\nThe report has been submitted."
        }
        
        MaterialAlertDialogBuilder(this)
            .setTitle("Found Person Reported")
            .setMessage(message)
            .setPositiveButton("OK") { dialog, _ ->
                dialog.dismiss()
                resetForm()
            }
            .show()
    }
    
    private fun resetForm() {
        binding.reporterNameInput.text?.clear()
        binding.reporterContactInput.text?.clear()
        binding.imagePreview.setImageBitmap(null)
        binding.imagePreview.visibility = View.GONE
        binding.locationText.text = "📍 Location not set"
        currentPhotoPath = null
        currentLatitude = 0.0
        currentLongitude = 0.0
    }
}
