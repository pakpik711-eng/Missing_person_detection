import { StatusBar } from 'expo-status-bar';
import * as ImagePicker from 'expo-image-picker';
import * as Location from 'expo-location';
import { useMemo, useState } from 'react';
import {
  ActivityIndicator,
  Alert,
  Image,
  Platform,
  SafeAreaView,
  ScrollView,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
} from 'react-native';

const DEFAULT_SERVER = 'http://192.168.1.10:5000';

export default function App() {
  const [reporterName, setReporterName] = useState('');
  const [reporterContact, setReporterContact] = useState('');
  const [serverUrl, setServerUrl] = useState(DEFAULT_SERVER);
  const [photo, setPhoto] = useState(null);
  const [location, setLocation] = useState(null);
  const [locationStatus, setLocationStatus] = useState('Location not captured yet');
  const [submitting, setSubmitting] = useState(false);
  const [matches, setMatches] = useState([]);
  const [message, setMessage] = useState('');

  const isFormReady = useMemo(
    () => Boolean(photo && location && reporterName.trim() && reporterContact.trim() && serverUrl.trim()),
    [photo, location, reporterName, reporterContact, serverUrl]
  );

  const requestImage = async () => {
    const { status } = await ImagePicker.requestMediaLibraryPermissionsAsync();
    if (status !== 'granted') {
      Alert.alert('Permission denied', 'We need photo library access to select an image of the found person.');
      return;
    }

    const result = await ImagePicker.launchImageLibraryAsync({
      allowsEditing: true,
      quality: 0.8,
      mediaTypes: ImagePicker.MediaTypeOptions.Images,
    });

    if (!result.canceled) {
      setPhoto(result.assets[0]);
    }
  };

  const captureLocation = async () => {
    setLocationStatus('Requesting permission...');
    const { status } = await Location.requestForegroundPermissionsAsync();

    if (status !== 'granted') {
      setLocationStatus('Permission denied. Enable location to continue.');
      Alert.alert('Permission denied', 'Location access is required to share where the person was found.');
      return;
    }

    setLocationStatus('Locating...');
    const current = await Location.getCurrentPositionAsync({
      accuracy: Location.Accuracy.High,
    });
    setLocation(current);
    setLocationStatus(`Lat ${current.coords.latitude.toFixed(5)}, Lon ${current.coords.longitude.toFixed(5)}`);
  };

  const resetForm = () => {
    setPhoto(null);
    setLocation(null);
    setLocationStatus('Location not captured yet');
    setMatches([]);
    setMessage('');
  };

  const submitReport = async () => {
    if (!isFormReady) {
      Alert.alert('Missing info', 'Provide image, location, and your contact details.');
      return;
    }

    try {
      setSubmitting(true);
      setMessage('Submitting to server...');
      setMatches([]);

      const normalizedBase = serverUrl.trim().replace(/\/$/, '');
      const endpoint = `${normalizedBase}/api/report-found`;

      const formData = new FormData();
      const fileExt = photo.mimeType?.split('/')[1] || photo.uri.split('.').pop() || 'jpg';
      formData.append('image', {
        uri: photo.uri,
        name: `found_${Date.now()}.${fileExt}`,
        type: photo.mimeType || `image/${fileExt}`,
      });
      formData.append('lat', String(location.coords.latitude));
      formData.append('lon', String(location.coords.longitude));
      formData.append('reporter_name', reporterName.trim());
      formData.append('reporter_contact', reporterContact.trim());

      const response = await fetch(endpoint, {
        method: 'POST',
        body: formData,
        headers: Platform.OS === 'web' ? { 'Content-Type': 'multipart/form-data' } : undefined,
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.error || 'Unable to submit report');
      }

      setMessage(
        data.matches_found
          ? `Server found ${data.matches_found} potential match(es). Check terminal for full details.`
          : 'Report received. No matches yet, team notified.'
      );
      setMatches(data.matches || []);
      Alert.alert('Report sent', 'Check the Flask terminal for detailed match output.');
      resetForm();
    } catch (error) {
      setMessage(error.message);
      Alert.alert('Submission failed', error.message);
    } finally {
      setSubmitting(false);
    }
  };

  const renderMatchSummary = () => {
    if (!matches.length) return null;
    return (
      <View style={styles.matchCard}>
        <Text style={styles.sectionLabel}>Latest server response</Text>
        {matches.map((match, index) => (
          <View key={`${match.path}-${index}`} style={styles.matchRow}>
            <Text style={styles.matchText}>Match #{index + 1}</Text>
            <Text style={styles.matchMeta}>{match.path}</Text>
            <Text style={styles.matchMeta}>Confidence: {(match.confidence * 100).toFixed(2)}%</Text>
          </View>
        ))}
      </View>
    );
  };

  return (
    <SafeAreaView style={styles.screen}>
      <StatusBar style="dark" />
      <ScrollView contentContainerStyle={styles.container}>
        <Text style={styles.title}>Society Found-Person Reporter</Text>
        <Text style={styles.subtitle}>
          Capture a sighting, share where you are, and instantly alert the command center. Matches will appear in the
          Flask terminal.
        </Text>

        <View style={styles.card}>
          <Text style={styles.sectionLabel}>Reporter details</Text>
          <TextInput
            placeholder="Your name"
            value={reporterName}
            onChangeText={setReporterName}
            style={styles.input}
          />
          <TextInput
            placeholder="Contact number or email"
            value={reporterContact}
            onChangeText={setReporterContact}
            style={styles.input}
            keyboardType="default"
          />
        </View>

        <View style={styles.card}>
          <Text style={styles.sectionLabel}>Server address</Text>
          <TextInput
            placeholder="http://<your-ip>:5000"
            value={serverUrl}
            onChangeText={setServerUrl}
            style={styles.input}
            autoCapitalize="none"
          />
          <Text style={styles.helperText}>Use your computer&apos;s LAN IP instead of localhost for physical devices.</Text>
        </View>

        <View style={styles.card}>
          <Text style={styles.sectionLabel}>Found person photo</Text>
          {photo ? (
            <Image source={{ uri: photo.uri }} style={styles.preview} />
          ) : (
            <Text style={styles.helperText}>No photo selected yet.</Text>
          )}
          <TouchableOpacity style={styles.secondaryBtn} onPress={requestImage}>
            <Text style={styles.secondaryBtnLabel}>{photo ? 'Choose different photo' : 'Select photo from gallery'}</Text>
          </TouchableOpacity>
        </View>

        <View style={styles.card}>
          <Text style={styles.sectionLabel}>Location</Text>
          <Text style={styles.helperText}>{locationStatus}</Text>
          <TouchableOpacity style={styles.secondaryBtn} onPress={captureLocation}>
            <Text style={styles.secondaryBtnLabel}>Get current location</Text>
          </TouchableOpacity>
        </View>

        {message ? (
          <View style={styles.statusBubble}>
            <Text style={styles.statusText}>{message}</Text>
          </View>
        ) : null}

        {renderMatchSummary()}

        <TouchableOpacity
          style={[styles.primaryBtn, (!isFormReady || submitting) && styles.primaryBtnDisabled]}
          onPress={submitReport}
          disabled={!isFormReady || submitting}
        >
          {submitting ? <ActivityIndicator color="#fff" /> : <Text style={styles.primaryBtnLabel}>Upload & Notify</Text>}
        </TouchableOpacity>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  screen: {
    flex: 1,
    backgroundColor: '#ffffff',
  },
  container: {
    paddingHorizontal: 24,
    paddingTop: 28,
    paddingBottom: 48,
  },
  title: {
    fontSize: 28,
    fontWeight: '400',
    color: '#1f1f1f',
    marginBottom: 8,
  },
  subtitle: {
    color: '#6a6a6a',
    fontSize: 15,
    marginBottom: 28,
    lineHeight: 22,
  },
  card: {
    backgroundColor: '#ffffff',
    padding: 20,
    borderRadius: 0,
    borderWidth: 1,
    borderColor: '#ebebeb',
    marginBottom: 24,
  },
  sectionLabel: {
    fontWeight: '500',
    fontSize: 15,
    color: '#1f1f1f',
    marginBottom: 10,
  },
  input: {
    borderWidth: 1,
    borderColor: '#e4e4e4',
    borderRadius: 0,
    paddingHorizontal: 14,
    paddingVertical: 12,
    fontSize: 15,
    backgroundColor: '#fafafa',
    marginTop: 6,
  },
  helperText: {
    color: '#8a8a8a',
    fontSize: 13,
    marginTop: 8,
  },
  preview: {
    width: '100%',
    aspectRatio: 1,
    borderRadius: 0,
    borderWidth: 1,
    borderColor: '#e4e4e4',
    marginBottom: 12,
  },
  secondaryBtn: {
    borderRadius: 0,
    borderWidth: 1,
    borderColor: '#1f1f1f',
    paddingVertical: 12,
    alignItems: 'center',
  },
  secondaryBtnLabel: {
    color: '#1f1f1f',
    fontWeight: '500',
  },
  primaryBtn: {
    backgroundColor: '#1f1f1f',
    borderRadius: 0,
    paddingVertical: 16,
    alignItems: 'center',
    borderWidth: 1,
    borderColor: '#1f1f1f',
    marginTop: 12,
    marginBottom: 48,
  },
  primaryBtnDisabled: {
    opacity: 0.4,
  },
  primaryBtnLabel: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: '500',
  },
  statusBubble: {
    backgroundColor: '#f4f4f4',
    borderRadius: 0,
    padding: 14,
    borderWidth: 1,
    borderColor: '#e4e4e4',
    marginBottom: 24,
  },
  statusText: {
    color: '#333333',
    fontSize: 14,
  },
  matchCard: {
    backgroundColor: '#ffffff',
    padding: 18,
    borderRadius: 0,
    borderWidth: 1,
    borderColor: '#e4e4e4',
    marginBottom: 24,
  },
  matchRow: {
    borderTopWidth: 1,
    borderTopColor: '#f0f0f0',
    paddingTop: 10,
    marginTop: 10,
  },
  matchText: {
    fontWeight: '600',
    color: '#1f1f1f',
  },
  matchMeta: {
    color: '#6a6a6a',
    fontSize: 13,
    marginTop: 2,
  },
});
